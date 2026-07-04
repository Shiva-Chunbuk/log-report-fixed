You are working in `/app`. The input file is `/app/access.log`, an Apache-style access log with one request per non-empty line.

Create `/app/report.json` as a JSON object with these exact keys:

1. `total_requests`: the integer count of non-empty request lines in `/app/access.log`.
2. `unique_ips`: the integer count of distinct client IP addresses, using the first whitespace-delimited field on each non-empty line.
3. `top_path`: the request path string that appears most often inside the quoted HTTP request, such as `/index.html`; if paths are tied, choose the lexicographically smallest path among the tied paths.

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. The JSON object contains exactly the keys `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` is correct for `/app/access.log`.
4. `unique_ips` is correct for `/app/access.log`.
5. `top_path` is correct for `/app/access.log`, including the tie-break rule above.
