Analyze the Apache-style access log at /app/access.log and create a JSON report at /app/report.json.

The report must be valid JSON with exactly these keys: total_requests, unique_ips, and top_path.

Success criteria:
1. The file /app/report.json exists and is valid JSON.
2. total_requests is the total number of log entries.
3. unique_ips is the number of distinct client IP addresses.
4. top_path is the request path that appears most often in the log.