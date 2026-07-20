Analyze `/app/access.log` and write the report to `/app/report.json`.

1. `/app/report.json` must be a valid JSON object with exactly these fields: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must be the number of non-empty log entries in `/app/access.log`.
3. `unique_ips` must be the number of distinct client IP addresses, using the first field of each log entry.
4. `top_path` must be the request path that appears most often in the log.
