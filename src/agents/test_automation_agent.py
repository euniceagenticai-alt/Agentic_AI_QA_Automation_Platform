from playwright.async_api import async_playwright


async def test_automation_agent(demo_url, scenarios):
    """
    Agent 5: Executes approved QA browser scenarios using Playwright.
    """

    results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            args=["--no-sandbox"]
        )

        for scenario in scenarios:
            test_id = scenario["test_id"]
            test_name = scenario["test_name"]
            page = await browser.new_page()

            result = {
                "test_id": test_id,
                "test_name": test_name,
                "status": "FAIL",
                "details": ""
            }

            try:
                await page.goto(demo_url)

                if test_id == "TC-AUTO-001":
                    await page.title()
                    checks = [
                        await page.locator("#username").is_visible(),
                        await page.locator("#password").is_visible(),
                        await page.locator("button").is_visible()
                    ]
                    passed = all(checks)
                    result["details"] = "Login page elements verified."

                elif test_id == "TC-AUTO-002":
                    password_type = await page.locator(
                        "#password"
                    ).get_attribute("type")
                    passed = password_type == "password"
                    result["details"] = f"Password input type: {password_type}"

                elif test_id == "TC-AUTO-003":
                    username_required = await page.locator(
                        "#username"
                    ).get_attribute("required")
                    password_required = await page.locator(
                        "#password"
                    ).get_attribute("required")
                    passed = (
                        username_required is not None
                        and password_required is not None
                    )
                    result["details"] = "Mandatory field attributes checked."

                elif test_id == "TC-AUTO-004":
                    await page.locator("button").click()
                    form_valid = await page.locator(
                        "form"
                    ).evaluate("(form) => form.checkValidity()")
                    passed = form_valid is False
                    result["details"] = (
                        f"Form valid after empty submission: {form_valid}"
                    )

                elif test_id == "TC-AUTO-005":
                    await page.locator("#username").fill("qa_user")
                    await page.locator("#password").fill("TestPass123!")
                    await page.locator("button").click()
                    await page.wait_for_url("**/dashboard.html", timeout=5000)
                    heading = await page.locator("h1").inner_text()
                    passed = heading == "Welcome to the Dashboard"
                    result["details"] = f"Dashboard heading: {heading}"

                elif test_id == "TC-AUTO-006":
                    await page.locator("#username").fill("wrong_user")
                    await page.locator("#password").fill("wrong_password")
                    await page.locator("button").click()
                    message = await page.locator("#message").inner_text()
                    passed = message == "Invalid username or password"
                    result["details"] = f"Displayed message: {message}"

                else:
                    passed = False
                    result["details"] = "Scenario ID is not approved."

                result["status"] = "PASS" if passed else "FAIL"

            except Exception as error:
                result["status"] = "FAIL"
                result["details"] = str(error)

            finally:
                await page.close()

            results.append(result)

        await browser.close()

    passed_count = sum(
        1 for item in results if item["status"] == "PASS"
    )

    return {
        "agent": "Test Automation Agent",
        "total_tests": len(results),
        "passed": passed_count,
        "failed": len(results) - passed_count,
        "results": results
    }
