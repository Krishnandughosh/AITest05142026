# file_reader_mcp_server.py
# MCP File Reader Server — AI SDET Project

from fastmcp import FastMCP
from pathlib import Path

# ── Initialize Server ──────────────────────────────
mcpFileReaderAgent = FastMCP(
    name="FileReaderMCP",
    instructions="I can read, summarize, validate and search files from a folder."
)

# ── Supported file types ───────────────────────────
SUPPORTED_EXTENSIONS = {".txt", ".csv", ".json", ".log", ".dat",".pdf",".xml",".md",".yaml",".yml",".ini",".cfg",".py",".java",".js",".html",".css",".sql",".xlsx",".docx",".pptx"
                        ".doc",".xls",".ppt",".zip",".rar",".7z",".tar",".gz",".bz2",".mp4",".avi",".mkv",".mp3",".wav",".flac",".jpg",".jpeg",".png",".gif",".bmp",".svg"}


# ── Tool 1: LIST FILES ─────────────────────────────
@mcpFileReaderAgent.tool()
def list_files(folder_path: str) -> str:
    """
    List all supported files in a folder.
    Args:
        folder_path: Full path to the folder
    Returns:
        List of supported files found in folder
    """
    folder = Path(folder_path)

    if not folder.exists():
        return f"Error: Folder '{folder_path}' does not exist!"
    if not folder.is_dir():
        return f"Error: '{folder_path}' is not a folder!"

    files = [
        f for f in folder.iterdir()
        if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
    ]

    if not files:
        return f"No supported files found in '{folder_path}'"

    result = f"📁 Files in '{folder_path}':\n"
    for f in files:
        size = f.stat().st_size
        result += f"  → {f.name} ({f.suffix}) — {size} bytes\n"

    result += f"\nTotal: {len(files)} file(s) found"
    return result


# ── Tool 2: READ FILE ──────────────────────────────
@mcpFileReaderAgent.tool()
def read_file(file_path: str) -> str:
    """
    Read and return the full content of a file.
    Args:
        file_path: Full path to the file
    Returns:
        Full content of the file
    """
    file = Path(file_path)

    if not file.exists():
        return f"Error: File '{file_path}' does not exist!"
    if file.suffix.lower() not in SUPPORTED_EXTENSIONS:
        return f"Error: Unsupported file type '{file.suffix}'. Supported: {SUPPORTED_EXTENSIONS}"
    if file.stat().st_size == 0:
        return f"Error: File '{file.name}' is empty!"

    content = file.read_text(encoding="utf-8", errors="ignore")
    return f"📄 Content of '{file.name}':\n\n{content}"


# ── Tool 3: SUMMARIZE FILE ─────────────────────────
@mcpFileReaderAgent.tool()
def summarize_file(file_path: str, num_lines: int = 10) -> str:
    """
    Return a summary showing first N lines of a file.
    Args:
        file_path: Full path to the file
        num_lines: Number of lines to return (default 10)
    Returns:
        First N lines of the file as summary
    """
    file = Path(file_path)

    if not file.exists():
        return f"Error: File '{file_path}' does not exist!"
    if file.stat().st_size == 0:
        return f"Error: File '{file.name}' is empty!"

    lines = file.read_text(encoding="utf-8", errors="ignore").splitlines()
    total_lines = len(lines)
    preview = lines[:num_lines]

    result  = f"📋 Summary of '{file.name}':\n"
    result += f"   Total lines : {total_lines}\n"
    result += f"   File size   : {file.stat().st_size} bytes\n"
    result += f"   Showing     : first {min(num_lines, total_lines)} lines\n"
    result += f"{'─' * 40}\n"
    result += "\n".join(f"{i+1}: {line}" for i, line in enumerate(preview))

    return result


# ── Tool 4: SEARCH KEYWORD ─────────────────────────
@mcpFileReaderAgent.tool()
def search_keyword(file_path: str, keyword: str) -> str:
    """
    Search for a keyword in a file and return matching lines.
    Args:
        file_path: Full path to the file
        keyword  : Word or phrase to search for
    Returns:
        All lines containing the keyword with line numbers
    """
    file = Path(file_path)

    if not file.exists():
        return f"Error: File '{file_path}' does not exist!"
    if not keyword.strip():
        return "Error: Keyword cannot be empty!"

    lines = file.read_text(encoding="utf-8", errors="ignore").splitlines()
    matches = [
        (i + 1, line)
        for i, line in enumerate(lines)
        if keyword.lower() in line.lower()
    ]

    if not matches:
        return f"🔍 Keyword '{keyword}' not found in '{file.name}'"

    result  = f"🔍 Found '{keyword}' in '{file.name}' — {len(matches)} match(es):\n"
    result += f"{'─' * 40}\n"
    for line_num, line in matches:
        result += f"  Line {line_num:>4}: {line}\n"

    return result


# ── Tool 5: VALIDATE FILE ──────────────────────────
@mcpFileReaderAgent.tool()
def validate_file(file_path: str) -> str:
    """
    Validate a file — checks existence, type, size and readability.
    Args:
        file_path: Full path to the file
    Returns:
        Validation report for the file
    """
    file = Path(file_path)
    checks = []
    passed = 0
    failed = 0

    # Check 1 — exists
    if file.exists():
        checks.append("✅ File exists")
        passed += 1
    else:
        checks.append("❌ File does not exist")
        failed += 1
        return f"🔎 Validation Report: '{file.name}'\n" + "\n".join(checks)

    # Check 2 — is a file
    if file.is_file():
        checks.append("✅ Is a valid file (not a folder)")
        passed += 1
    else:
        checks.append("❌ Path is a folder, not a file")
        failed += 1

    # Check 3 — supported extension
    if file.suffix.lower() in SUPPORTED_EXTENSIONS:
        checks.append(f"✅ Supported file type ({file.suffix})")
        passed += 1
    else:
        checks.append(f"❌ Unsupported file type ({file.suffix})")
        failed += 1

    # Check 4 — not empty
    size = file.stat().st_size
    if size > 0:
        checks.append(f"✅ File is not empty ({size} bytes)")
        passed += 1
    else:
        checks.append("❌ File is empty (0 bytes)")
        failed += 1

    # Check 5 — readable
    try:
        file.read_text(encoding="utf-8", errors="ignore")
        checks.append("✅ File is readable")
        passed += 1
    except Exception as e:
        checks.append(f"❌ File is not readable: {e}")
        failed += 1

    result  = f"🔎 Validation Report: '{file.name}'\n"
    result += f"{'─' * 40}\n"
    result += "\n".join(checks)
    result += f"\n{'─' * 40}\n"
    result += f"📊 Result: {passed} passed | {failed} failed"

    if failed == 0:
        result += "\n🎉 File is valid and ready to use!"
    else:
        result += "\n⚠️  Fix the above issues before using this file."

    return result


# ── Tool 6: FOLDER SUMMARY ─────────────────────────
@mcpFileReaderAgent.tool()
def folder_summary(folder_path: str) -> str:
    """
    Get a full summary of all files in a folder with details.
    Args:
        folder_path: Full path to the folder
    Returns:
        Detailed summary of all files in the folder
    """
    folder = Path(folder_path)

    if not folder.exists():
        return f"Error: Folder '{folder_path}' does not exist!"

    all_files = [f for f in folder.iterdir() if f.is_file()]
    supported  = [f for f in all_files if f.suffix.lower() in SUPPORTED_EXTENSIONS]
    unsupported = [f for f in all_files if f.suffix.lower() not in SUPPORTED_EXTENSIONS]

    result  = f"📁 Folder Summary: '{folder_path}'\n"
    result += f"{'─' * 40}\n"
    result += f"Total files      : {len(all_files)}\n"
    result += f"Supported files  : {len(supported)}\n"
    result += f"Unsupported files: {len(unsupported)}\n"
    result += f"{'─' * 40}\n"

    if supported:
        result += "\n✅ Supported Files:\n"
        for f in supported:
            size = f.stat().st_size
            lines = len(f.read_text(encoding="utf-8", errors="ignore").splitlines())
            result += f"  → {f.name:<30} {f.suffix:<6} {size:>8} bytes   {lines} lines\n"

    if unsupported:
        result += "\n⚠️  Unsupported Files (skipped):\n"
        for f in unsupported:
            result += f"  → {f.name}\n"

    return result


# ── Start Server ───────────────────────────────────
if __name__ == "__main__":
    mcpFileReaderAgent.run(transport="stdio")
    # "D:\\Works_code\\AITest\\AI_Agent\\MCP\\file_reader_mcp_server.py"
    # "D:\\Works_code\\AITest\\AI_Agent\\MCP\\simple_calculator_mcp_server.py"
    