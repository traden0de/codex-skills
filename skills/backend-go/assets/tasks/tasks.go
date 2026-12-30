package tasks

import (
	"encoding/json"
	"log/slog"
	"net/http"
	"regexp"
	"strconv"
)

var taskID = regexp.MustCompile("^[1-9][0-9]{0,8}$")

type task struct {
	ID    int    `json:"id"`
	Title string `json:"title"`
}

func Handler() http.Handler {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /tasks/{id}", getTask)

	return mux
}

func getTask(w http.ResponseWriter, r *http.Request) {
	raw := r.PathValue("id")
	id, err := strconv.Atoi(raw)

	if err != nil || !taskID.MatchString(raw) {
		writeJSON(w, http.StatusBadRequest, map[string]string{
			"code": "invalid_id",
		})

		return
	}

	if id != 1 {
		writeJSON(w, http.StatusNotFound, map[string]string{
			"code": "task_not_found",
		})

		return
	}

	writeJSON(w, http.StatusOK, task{
		ID:    id,
		Title: "Demo",
	})
}

func writeJSON(w http.ResponseWriter, status int, value any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)

	if err := json.NewEncoder(w).Encode(value); err != nil {
		slog.Warn("task response write failed", "status", status)
	}
}
