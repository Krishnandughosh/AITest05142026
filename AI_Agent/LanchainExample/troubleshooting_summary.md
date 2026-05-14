# 🎭 Playwright + LangChain in Jupyter (Windows) — Troubleshooting Summary

---

## 🔢 Step-by-Step Journey

---

### 🟥 Step 1 — First Attempt: Used `create_async_playwright_browser()`

**Code:**
```python
from langchain_community.tools.playwright.utils import create_async_playwright_browser
async_browser = create_async_playwright_browser(headless=True)
```

**❌ Error:**
```
RuntimeError: This event loop is already running
```

**🔍 Root Cause:**
- Jupyter Notebook internally runs its **own `asyncio` event loop**
- `create_async_playwright_browser()` calls `run_async()` which tries to **start a second loop**
- Python strictly disallows two event loops running simultaneously in the same thread

---

### 🟥 Step 2 — Added `nest_asyncio` + `WindowsSelectorEventLoopPolicy`

**Code:**
```python
import nest_asyncio
nest_asyncio.apply()
asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
pw = await async_playwright().start()
```

**❌ Error:**
```
NotImplementedError  (subprocess transport)
```

**🔍 Root Cause:**
- `WindowsSelectorEventLoopPolicy` forces Python to use `SelectorEventLoop`
- Playwright **internally spawns a browser subprocess** using pipe/subprocess transport
- `SelectorEventLoop` on Windows does **NOT support subprocess pipe transport**
- Only `ProactorEventLoop` supports this on Windows

---

### 🟥 Step 3 — Removed Policy, Kept `nest_asyncio` with `ProactorEventLoop`

**Code:**
```python
import nest_asyncio
nest_asyncio.apply()   # No policy change — keep default ProactorEventLoop
pw = await async_playwright().start()
```

**❌ Error:**
```
NotImplementedError  (same subprocess transport error!)
```

**🔍 Root Cause:**
- Python **3.13** introduced **stricter subprocess pipe restrictions** inside already-running event loops
- Even with `ProactorEventLoop` active, `nest_asyncio`'s loop-patching technique can no longer inject subprocess transport support into an **existing running loop**
- This is a deeper Python 3.13 internal change — no asyncio policy setting can fix it

---

### 🟩 Step 4 — FINAL FIX: Thread Isolation with a Fresh `ProactorEventLoop` ✅

**Code:**
```python
import asyncio, threading
from concurrent.futures import Future

def run_in_new_loop(coro):
    result_future = Future()
    def thread_target():
        loop = asyncio.ProactorEventLoop()   # brand new loop, isolated from Jupyter
        asyncio.set_event_loop(loop)
        try:
            result_future.set_result(loop.run_until_complete(coro))
        except Exception as e:
            result_future.set_exception(e)
        finally:
            loop.close()
    t = threading.Thread(target=thread_target, daemon=True)
    t.start(); t.join()
    return result_future.result()

# Every Playwright task wrapped like this:
async def my_task():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=True)
        # ... your code ...
        await browser.close()

run_in_new_loop(my_task())   # ← call from any Jupyter cell
```

**✅ Why this works:**
- Playwright runs inside a **completely separate background thread**
- That thread creates its **own fresh `ProactorEventLoop`** from scratch
- Jupyter's loop is **never touched, never patched, never conflicted**
- Subprocess transport works perfectly because the new loop has no existing restrictions

---

## 📊 Summary Table

| Step | Approach | Error | Root Cause |
|:---:|---|---|---|
| 1 | `create_async_playwright_browser()` | `RuntimeError: loop already running` | Jupyter already has a running loop — can't start another |
| 2 | `nest_asyncio` + `WindowsSelectorEventLoopPolicy` | `NotImplementedError` | `SelectorEventLoop` doesn't support subprocess pipes on Windows |
| 3 | `nest_asyncio` + `ProactorEventLoop` (default) | `NotImplementedError` | Python 3.13 blocks nested subprocess creation in patched loops |
| ✅ 4 | **Thread isolation + fresh `ProactorEventLoop`** | **None — works!** | Playwright gets its own clean isolated loop, zero conflict with Jupyter |

---

## 💡 Key Takeaways

> **1. Jupyter's built-in event loop is the root of all these conflicts.**  
> Any approach that tries to work *within* Jupyter's loop (patching, policy changes) will eventually break — especially on newer Python versions.

> **2. `WindowsSelectorEventLoopPolicy` is a trap on Windows.**  
> It's sometimes suggested as a Jupyter asyncio fix, but it removes subprocess support — which Playwright fundamentally requires to launch browsers.

> **3. `nest_asyncio` is not future-proof.**  
> It works for simple async cases but patches the loop in a way Python 3.13+ no longer fully supports for subprocess-heavy libraries like Playwright.

> **4. Thread isolation is the only robust, version-proof solution.**  
> Running Playwright in a background thread with its own `asyncio.ProactorEventLoop` gives it a completely clean environment — no Jupyter interference, no Python version surprises.

> **5. Always use `async with async_playwright()` context manager.**  
> It handles startup and cleanup cleanly. Avoid holding `pw` objects across cells or reusing them — always create fresh inside the thread function.

---

## ⚙️ Environment Where This Was Resolved

| Property | Value |
|---|---|
| OS | Windows 11 |
| Python | 3.13.x |
| Jupyter | Notebook / JupyterLab |
| Library | `langchain-community` + `playwright` |
| Final Pattern | Thread-isolated `ProactorEventLoop` |
