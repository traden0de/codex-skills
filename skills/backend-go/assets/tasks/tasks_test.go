package tasks

import (
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

func TestTask(t *testing.T) {
	router := Handler()
	cases := []struct {
		input  string
		status int
		body   string
	}{
		{"1", 200, `{"id":1,"title":"Demo"}`},
		{"2", 404, `{"code":"task_not_found"}`},
		{"0", 400, `{"code":"invalid_id"}`},
		{"01", 400, `{"code":"invalid_id"}`},
		{"1x", 400, `{"code":"invalid_id"}`},
		{"1000000000", 400, `{"code":"invalid_id"}`},
	}

	for _, tc := range cases {
		t.Run(tc.input, func(t *testing.T) {
			request := httptest.NewRequest(http.MethodGet, "/tasks/"+tc.input, nil)
			recorder := httptest.NewRecorder()

			router.ServeHTTP(recorder, request)

			if recorder.Code != tc.status || strings.TrimSpace(recorder.Body.String()) != tc.body {
				t.Fatalf("got %d %s, want %d %s", recorder.Code, recorder.Body, tc.status, tc.body)
			}
		})
	}
}
