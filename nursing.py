from playwright.sync_api import sync_playwright
import time
import os

LOGIN_URL = "https://flmdpcn6yhca0x3cetapp.ecwcloud.com/mobiledoc/jsp/webemr/login/newLogin.jsp"

USERNAME = "VishwaShah"           # use env vars in real use
PASSWORD = "MedicalBilling@!13"

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        user_data_dir="ecw_profile",
        headless=False,
        viewport=None
    )

    page = context.new_page()
    page.goto(LOGIN_URL, wait_until="domcontentloaded", timeout=60000)

    # ---------- Username ----------
    page.wait_for_selector("input[type='text']", timeout=60000)
    page.type("input[type='text']", USERNAME, delay=120)
    page.click("#nextStep")

    # ---------- Password ----------
    page.wait_for_selector("input[type='password']", timeout=60000)

    # IMPORTANT: type slowly to trigger validation
    page.type("input[type='password']", PASSWORD, delay=150)

    # Give JS time to enable button
    page.wait_for_timeout(2000)

    # ---------- Wait until Login button is ENABLED ----------
    page.wait_for_function("""
        () => {
            const btn = document.querySelector('#Login');
            return btn && !btn.disabled;
        }
    """, timeout=60000)

    # Click Login (real user click)
    page.click("#Login")

    print("✅ Login button clicked successfully")

    # ---------- Dashboard ----------
    page.wait_for_selector("#jellybean-panelLink22", timeout=60000)
    page.click("#jellybean-panelLink22")

    print("✅ Dashboard loaded and button clicked")

    page.wait_for_timeout(10000)
    context.close()

# ---- WAIT FOR RESULTS TABLE ----
