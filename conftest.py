import pytest
import csv
import datetime

results = []

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
	outcome = yield
	report = outcome.get_result()
	if report.when == "call":
		results.append({
			"test": item.name,

			"result": "PASSED" if report.passed else "FAILED",
			"duration": f"{report.duration:.4f}s",
			"timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
		})

def pytest_sessionfinish(session, exitstatus):
	print(f"\n{'='*50}")
	print(f"📋 TEST REPORT — {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
	print(f"{'='*50}")
	passed = sum(1 for r in results if r["result"] == "PASSED")
	failed = len(results) - passed
	for r in results:
		icon = "✅" if r["result"] == "PASSED" else "❌"
		print(f"{icon} {r['test']} ({r['duration']})")
	print(f"{'='*50}")

	print(f"Results: {passed}/{len(results)} passed | {failed} failed")
	with open("test-results.csv", "w", newline="") as f:
		writer = csv.DictWriter(f, fieldnames=["test","result","duration","timestamp"])
		writer.writeheader()
		writer.writerows(results)
	print(f"💾 Saved to test-results.csv")