# demo-shop (sandbox patient)

A deliberately small shop library used as the patient for CI Coroner. The
scenario generator (`coroner/world.py`) copies this folder into a fresh git
repository, writes a commit history on top of it, and plants one of three kinds
of red build: a flaky test, a real regression, or an environment failure.

Nothing in here is production code. `quarantine.txt` lists test node ids that
the test run skips; it is the only file a quarantine PR may change.

## GitHub mode

This repository is the sandbox CI Coroner watches in GitHub mode. `.github/workflows/ci.yml`
runs pytest on every push to main and uploads `junit.xml` as the artifact `junit`. When a run
on main fails, CI Coroner reruns the failing tests, bisects, and opens one pull request or
issue here. It never merges and never pushes to main.

Usage: `from shop.cart import total`.
