# Creating the playwright server (Async Version)
from fastmcp import FastMCP
from playwright.async_api import async_playwright          # ✅ async API
import asyncio

# ── Step 1: Initialize server ──────────────────────
mcpAgent = FastMCP(
    name="SimplePlaywrightMCP",
    instructions="A simple MCP server that uses Playwright to perform web automation tasks."
)

browser = None
page = None
playwright_instance = None


# ── Browser lifecycle helpers ──────────────────────

async def check_browser_status():
    """Initialize browser and page if not already running."""
    global browser, page, playwright_instance
    if browser is None or page is None:
        playwright_instance = await async_playwright().start()                  # ✅ await the coroutine
        browser = await playwright_instance.chromium.launch(headless=False)     # ✅ await launch
        page = await browser.new_page()                                         # ✅ await new page
    else:
        print("Browser already initialized.")
    return page


async def close_browser():
    """Close the browser and stop the Playwright instance."""
    global browser, page, playwright_instance
    if browser is not None:
        await browser.close()                                                   # ✅ await close
        browser = None
        page = None
    else:
        print("No browser to close.")

    if playwright_instance is not None:
        await playwright_instance.stop()                                        # ✅ await stop
        playwright_instance = None


# ── Step 2: Register tools ─────────────────────────

@mcpAgent.tool(name="navigate", description="Navigate to a URL")
async def navigate(url: str) -> str:                                            # ✅ async def
    """
    Navigate to a URL.
    Args:
        url (str): The URL to navigate to.
    Returns:
        str: A message indicating the result of the navigation.
    """
    try:
        pagelocal = await check_browser_status()                                # ✅ await
        await pagelocal.goto(url)                                               # ✅ await
        return f"Successfully navigated to {url}"
    except Exception as e:
        return f"Error navigating to {url}: {str(e)}"
    finally:
        print("Navigation tool executed.")


@mcpAgent.tool(name="click_element", description="Click an element on the page")
async def click_element(selector: str) -> str:                                  # ✅ async def
    """
    Click an element on the page.
    Args:
        selector (str): The CSS selector of the element to click, or XPath selector
                        (e.g., "//button[@id='submit']" or "//*[contains(text(), 'Login')]")
    Returns:
        str: A message indicating the result of the click operation.
    """
    try:
        pagelocal = await check_browser_status()                                # ✅ await
        element = pagelocal.locator(selector)                                   # locator() is sync — no await needed
        await element.click()                                                   # ✅ await
        return f"Successfully clicked element with selector: {selector}"
    except Exception as e:
        return f"Error clicking element with selector {selector}: {str(e)}"
    finally:
        print("Click element tool executed.")


@mcpAgent.tool(name="get_text", description="Get the text content of an element")
async def get_text(selector: str) -> str:                                       # ✅ async def
    """
    Get the text content of an element.
    Args:
        selector (str): The CSS selector of the element, or XPath selector
                        (e.g., "//div[@id='content']" or "//*[contains(text(), 'Hello')]")
    Returns:
        str: The text content of the element.
    """
    try:
        pagelocal = await check_browser_status()                                # ✅ await
        element = pagelocal.locator(selector)                                   # locator() is sync — no await needed
        return await element.text_content()                                     # ✅ await
    except Exception as e:
        return f"Error getting text from element with selector {selector}: {str(e)}"
    finally:
        print("Get text tool executed.")


@mcpAgent.tool(name="get_title", description="Get the title of the page")
async def get_title() -> str:                                                   # ✅ async def
    """
    Get the title of the page.
    Returns:
        str: The title of the page.
    """
    try:
        pagelocal = await check_browser_status()                                # ✅ await
        return await pagelocal.title()                                          # ✅ await
    except Exception as e:
        return f"Error getting page title: {str(e)}"
    finally:
        print("Get title tool executed.")


@mcpAgent.tool(name="close_browser", description="Close the browser")
async def close_browser_tool() -> str:                                          # ✅ async def
    """
    Close the browser.
    Returns:
        str: A message indicating the result of closing the browser.
    """
    try:
        await close_browser()                                                   # ✅ await
        return "Browser closed successfully."
    except Exception as e:
        return f"Error closing browser: {str(e)}"
    finally:
        print("Close browser tool executed.")


@mcpAgent.tool(name="fill_input", description="Fill an input field on the page")
async def fill_input(selector: str, value: str) -> str:                         # ✅ async def
    """
    Fill an input field on the page.
    Args:
        selector (str): The CSS selector of the input field.
        value (str): The value to fill in the input field.
    Returns:
        str: A message indicating the result of the fill operation.
    """
    try:
        pagelocal = await check_browser_status()                                # ✅ await
        element = pagelocal.locator(selector)                                   # locator() is sync — no await needed
        await element.fill(value)                                               # ✅ await
        return f"Successfully filled input field with selector: {selector}"
    except Exception as e:
        return f"Error filling input field with selector {selector}: {str(e)}"
    finally:
        print("Fill input tool executed.")


# ── Step 3: Start the server ───────────────────────

# async def main():
#     try:
#         mcpAgent.run(transport="stdio")
#     finally:
#         await close_browser()                                                   # ✅ await on shutdown


if __name__ == "__main__":
     mcpAgent.run(transport="stdio")
    #  try:
    #     mcpAgent.run(transport="stdio")
    # finally:
    #     await close_browser()  
    # asyncio.run(main())                                                         # ✅ run async entry point