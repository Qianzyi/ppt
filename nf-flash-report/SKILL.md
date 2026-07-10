---
name: nf-flash-report
description: Generate NF product publicity flash reports by directly copying Tencent Docs spreadsheet data from the webpage without logging in. Use when the user asks for a single-day or date-range Chinese daily/weekly report of 产品宣发快讯, ETF类快讯, 主动权益类快讯, promoted products, and publishing platforms from 腾讯文档/腾讯表格 links.
---

# NF Flash Report

## Purpose

Create Chinese NF快讯日报 or 周报 summaries from Tencent Docs sheet data.

Supported outputs:

- Single day: `2026年7月3日一共已发布XX条产品宣发快讯...`
- Date range or weekly report: `2026年6月29日至2026年7月9日，一共已发布XXXX条产品宣发快讯...`

Weekly report definition: when the user asks for a 周报 and provides one date, the report range is from Monday of that date's calendar week through the user-provided date, inclusive. Example: if the user asks for `2026年7月10日周报`, use `2026年7月6日至2026年7月10日`.

The only Tencent Docs acquisition workflow for this skill is: open the webpage without logging in, focus the sheet grid, copy all visible sheet data with `Ctrl+A` and `Ctrl+C`, then summarize the copied TSV with `scripts/summarize_nf_flash.py`.

## Absolute Safety Boundary

The Tencent Docs spreadsheet may have edit permission enabled, but this skill must treat it as read-only. The agent may copy only. It must never perform any action that can change table content, sheet state, document metadata, or permissions.

Allowed actions only:

- Open or navigate to the Tencent Docs URL.
- Switch to the target month sheet tab by clicking a visible sheet tab or using a known tab URL.
- Click once inside the spreadsheet grid only to focus/select.
- Press `Ctrl+A`.
- Press `Ctrl+C`.
- Read the local clipboard.

Forbidden actions:

- Do not log in to Tencent Docs.
- Do not ask the user to log in.
- Do not request, apply for, grant, or change permissions.
- Do not type into the sheet.
- Do not paste into the sheet.
- Do not press `Delete`, `Backspace`, `Ctrl+V`, `Ctrl+X`, `Enter` for editing, or any shortcut that changes content.
- Do not use toolbar buttons, menus, formatting controls, filters, sorting, formulas, insert/delete row or column, save/export, share settings, or permission settings.
- Do not edit, create, move, rename, delete, hide, sort, filter, protect, or format any cell, row, column, sheet, or document metadata.
- Do not send HTTP `POST`, `PUT`, `PATCH`, `DELETE`, or mutation requests to Tencent Docs APIs.
- Do not call permission, collaboration, edit, import, export, save, or write endpoints.
- Do not use cookies, tokens, credentials, or account login state.
- Do not use screenshots, OCR, page scrolling, or visual row reading to infer table data.
- If a dialog, warning, permission prompt, login wall, or unexpected editing state appears, stop and report that the webpage-copy path is blocked.

## Required Inputs

Ask for missing values only when they are not clear:

- Tencent Docs sheet link.
- Either one target date, one weekly report anchor date, or a start date and end date.
- Whether to count only product publicity rows. Default: count rows whose `宣传分类（固收+、ETF、主动权益）` is `ETF` or `主动权益`; exclude `/`, blank, `指数基金`, and non-product rows such as `司南投顾`.

If the user writes an incomplete date range such as `2026年6月29日至2026年7月日`, infer the end date from the latest copied sheet date only if the copied data makes it obvious; otherwise ask one concise clarification.

## Tencent Docs Webpage Copy Workflow

Use this workflow whenever the user provides a Tencent Docs sheet link.

1. Open the Tencent Docs link in a visible browser automation session if available.
2. Do not log in and do not ask the user to log in.
3. Do not change sharing, copy, or edit permissions.
4. Navigate to the relevant month sheet tab. If a known tab id is available in the URL, use it directly; otherwise click only the visible sheet tab.
5. Click once inside the spreadsheet grid to focus the sheet.
6. Press `Ctrl+A`.
7. Press `Ctrl+C`.
8. Read the clipboard as TSV.
9. Verify the copied data has a normal table header including `发布日期`, `产品`, `宣传分类（固收+、ETF、主动权益）`, and `发送平台`.
10. If the clipboard is not tabular or has only a few lines, click inside the sheet canvas and repeat only steps 6-8 one more time. The formula bar can capture focus; never type or edit to fix focus.
11. If the second copy attempt fails, stop and report that direct webpage copy failed in the current environment.

For multi-month ranges, copy each needed month sheet separately and append the TSV content into one text file before running the script.

## Browser Commands

Prefer Playwright CLI when available. These commands must remain copy-only:

```powershell
npx --yes --package @playwright/cli playwright-cli open "https://docs.qq.com/sheet/..." --headed
npx --yes --package @playwright/cli playwright-cli goto "https://docs.qq.com/sheet/...?tab=..."
npx --yes --package @playwright/cli playwright-cli mousemove 180 310
npx --yes --package @playwright/cli playwright-cli mousedown
npx --yes --package @playwright/cli playwright-cli mouseup
npx --yes --package @playwright/cli playwright-cli press Control+A
npx --yes --package @playwright/cli playwright-cli press Control+C
```

Do not use Playwright `fill`, `type`, `select`, `upload`, `drop`, `eval` that mutates page state, or any command that writes to the document.

After copying, verify:

```powershell
$clip = Get-Clipboard -Raw
($clip -split "`r?`n").Count
($clip -split "`r?`n")[0]
```

The header must include `发布日期`, `产品`, `宣传分类（固收+、ETF、主动权益）`, and `发送平台`.

## Script Usage

Save copied TSV into a file or pipe clipboard text to the script.

Single day:

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new()
$env:PYTHONUTF8 = "1"
Get-Clipboard -Raw | python "C:\Users\60346\.codex\skills\nf-flash-report\scripts\summarize_nf_flash.py" --date 2026-07-03
```

Date range or weekly report:

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new()
$env:PYTHONUTF8 = "1"
Get-Content .\merged.tsv -Raw | python "C:\Users\60346\.codex\skills\nf-flash-report\scripts\summarize_nf_flash.py" --start-date 2026-06-29 --end-date 2026-07-09
```

Weekly report from a user-provided date:

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new()
$env:PYTHONUTF8 = "1"
Get-Clipboard -Raw | python "C:\Users\60346\.codex\skills\nf-flash-report\scripts\summarize_nf_flash.py" --week-date 2026-07-10
```

On Windows, set `$OutputEncoding` before piping Chinese TSV into Python; otherwise Chinese column names may become `?` and the script will report missing columns. If `python` is unavailable, use the bundled runtime Python if known from the current environment.

## Output Rules

- Keep the final answer to one polished Chinese paragraph unless the user asks for evidence.
- Use Arabic numerals for counts.
- For ETF重点推广产品, list 3-5 high-frequency product themes or names, removing `ETF南方`, codes, share classes, and repeated suffixes when possible.
- For主动权益重点推广产品, list 2-4 concise names, usually beginning with `南方`.
- Preserve platform wording from the user's template when appropriate. If copied data only shows `财联社` and `有连云`, write `发布平台覆盖财联社、界面有连云等。`
- Mention exclusions briefly only when they materially affect the count or the user may question the discrepancy.

## Templates

Single day:

```text
YYYY年M月D日一共已发布N条产品宣发快讯：（1）ETF类产品宣发快讯共E条，重点推广产品涵盖A、B、C等。（2）主动权益类宣发快讯共Q条，重点推广产品涵盖X、Y等。发布平台覆盖P、Q等。
```

Date range or weekly report:

```text
YYYY年M月D日至YYYY年M月D日，一共已发布N条产品宣发快讯：（1）ETF类产品宣发快讯共E条，重点推广产品涵盖A、B、C等。（2）主动权益类宣发快讯共Q条，重点推广产品涵盖X、Y等。发布平台覆盖P、Q等。
```

For 周报, compute the start date as the Monday of the user-provided date's week and the end date as the user-provided date.
