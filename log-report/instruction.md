# Access log summary report

An Apache-style access log is in the working directory at `/app/access.log`.
Parse it and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the total number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses (the first
  whitespace-separated field of each line).
- `top_path` (string): the request path (the target of the HTTP request) that
  appears most often across all requests.

## Success criteria

1. `/app/report.json` exists and contains a valid JSON object.
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the most frequently requested path.
