import { readFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { extname, resolve } from 'node:path';

const requireFromProject = createRequire(resolve('package.json'));
const paths = process.argv.slice(2);

let issues = 0;
let incomplete = false;

const checkCode = (path, text, report) => {
    const ts = requireFromProject('typescript');
    const source = ts.createSourceFile(path, text, ts.ScriptTarget.Latest, true);

    if (source.parseDiagnostics.length) {
        const first = source.parseDiagnostics[0];

        throw new Error(ts.flattenDiagnosticMessageText(first.messageText, '\n'));
    }

    const line = (offset) => source.getLineAndCharacterOfPosition(offset).line + 1;
    const start = (node) => line(node.getStart(source));
    const end = (node) => line(node.getEnd() - 1);

    const compressed = (nodes) => {
        return nodes.some((node, index) => {
            return index > 0 && start(node) === end(nodes[index - 1]);
        });
    };

    const visit = (node) => {
        if (ts.isBlock(node) && node.statements.length && start(node) === end(node)) {
            report(start(node), 'Разверните блок с операторами.');
        } else if ((ts.isBlock(node) || ts.isSourceFile(node)) && compressed(node.statements)) {
            report(start(node), 'Разделите соседние операторы.');
        }

        if (ts.isObjectLiteralExpression(node) && compressed(node.properties)) {
            report(start(node), 'Разнесите свойства объекта.');
        }

        if (ts.isJsxSelfClosingElement(node) || ts.isJsxOpeningElement(node)) {
            const attrs = node.attributes.properties;

            if (attrs.length > 1 && (compressed(attrs) || start(node) === start(attrs[0]))) {
                report(start(node), 'Разверните атрибуты JSX.');
            }
        }

        if (ts.isJsxElement(node) || ts.isJsxFragment(node)) {
            const nested = node.children.some((child) => {
                return ts.isJsxElement(child) || ts.isJsxSelfClosingElement(child)
                    || ts.isJsxFragment(child);
            });

            if (nested && start(node) === end(node)) {
                report(start(node), 'Разверните вложенную разметку JSX.');
            }
        }

        ts.forEachChild(node, visit);
    };

    visit(source);
};

const checkStyles = (text, extension, report) => {
    const parser = requireFromProject(extension === '.scss' ? 'postcss-scss' : 'postcss');
    const root = parser.parse(text);

    root.walk((node) => {
        if (node.type !== 'rule' && node.type !== 'atrule') {
            return;
        }

        if (!node.nodes?.length) {
            return;
        }

        const { start, end } = node.source;

        if (start.line === end.line) {
            report(start.line, 'Разверните блок стилей.');
            return;
        }

        let lastLine = start.line;

        for (const child of node.nodes) {
            if (child.type === 'comment') {
                continue;
            }

            const childStart = child.source.start.line;
            const childEnd = child.source.end.line;

            if (child.type === 'decl' && (childStart === lastLine || childEnd === end.line)) {
                report(childStart, 'Выделите свойству отдельную строку.');
            }

            lastLine = childEnd;
        }
    });
};

if (!paths.length) {
    console.error('Укажите пути к файлам JS, JSX, TS, TSX, CSS или SCSS.');
    process.exitCode = 2;
} else {
    for (const path of paths) {
        const report = (line, message) => {
            console.log(path + ':' + line + ' — ' + message);
            issues += 1;
        };

        try {
            const extension = extname(path).toLowerCase();
            const text = await readFile(path, 'utf8');

            if (['.js', '.jsx', '.ts', '.tsx'].includes(extension)) {
                checkCode(path, text, report);
            } else if (['.css', '.scss'].includes(extension)) {
                checkStyles(text, extension, report);
            } else {
                throw new Error('Формат файла не поддерживается.');
            }
        } catch (error) {
            incomplete = true;
            console.error(path + ' — ' + error.message);
        }
    }

    console.log('Замечаний по оформлению — ' + issues);

    if (incomplete) {
        process.exitCode = 2;
    } else if (issues > 0) {
        process.exitCode = 1;
    }
}
