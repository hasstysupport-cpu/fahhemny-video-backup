# Recordings inventory (phone clips and screen recordings)
Method: 10 frames per file (about every dur/10) plus OCR every 2s on all files, checked for key/token text. Frame-level only: no audio, and sampling every 2s can miss a flash. "Unsafe" = a secret is visible or likely visible.
Gemini key retrieval (AI Studio) = video-3db91ed8.mp4.

| File | Len | What it shows | Secret readable? |
|---|---|---|---|
| video-3db91ed8 | 14.8s | AI Studio: Gemini API keys docs page (0-1.5s), Welcome to Google AI Studio (1.5-5s), "What brings you" (5-9s), "Make your first API call" snippet (9.3-11.5s), AI Studio logo (11.5-12s), API Keys list (12.3-14.8s, key shown only as last 4 chars, plus project ID and "Copied to clipboard"). | No full key anywhere. Safe 0-12.0s. After 12.3s only the last 4 chars and the project ID show, so not used. |
| part_4959_c-dff9edd7 | 77s | Supabase: GitHub authorize, project creation, Access Tokens page. | UNSAFE about 70-77s (token). Safe before. Belongs to sections 12-13. |
| part_41d9_c-238cfbc0 | 86s | Z.ai image chat: color wheel tool, logo prompt, generation of the Fahhemny logo, vote screens. | No key seen. |
| video-00b28437 | 14s | Z.ai chat sign-in screen (Continue with Google or Email). | No. |
| video-3403d053 | 78s | Z.ai chat: Fahhemny AI Developer session; fahmni-mcv-ai.vercel.app deploy message, editing the logo and colors. | No key seen. |
| video-3a431357 | 108s | The live site on the phone: sign-up form (0-12s), lesson text entry (20-40s), AI explain, quiz (60-98s), profile. | UNSAFE about 5-12s: the phone's password manager list shows key-like strings and a typed password as dots. Safe from 27s on (checked 27-34s, 42-46s, 84-98s). Used in the preview videos only from 27s and 42s; used in section 14 only 84-98s. |
| video-3e86dc85 | 78s | Z.ai chat: deploy tasks (GitHub repo, Vercel, Supabase). | UNSAFE from the verification-code frame onward (code on screen). |
| video-4b17779b | 24.5s | Z.ai chat with a key pasted into the chat. | UNSAFE (whole clip). |
| video-5a738d61 | 41s | Arabic fonts website browsing, then the Z.ai chat. | No. |
| video-707044d2 | 46s | Z.ai Plugins: GitHub OAuth authorize, Vercel MCP connect, error page. | Partly: OAuth callback URL with a one-time code at about 12-15s. Avoid that part. |
| video-a091212e | 11s | Z.ai: start screen, pasted full prompt, agent thinking. | No. |
| video-bf4bb634 | 36s | GitHub sign-up (Google sign-in screen, username, create account), welcome page, create repository fahmni-ai. | Gmail test address visible (allowed). No secret. |
| video-d08fd2f7 | 44s | Vercel sign-up: Google, phone verification, plan choice, GitHub authorize and install. | Phone verification screen shows a placeholder number only. No secret seen. |
| video-df173174 | 63s | GitHub dashboard, then Developer settings, Personal access tokens (classic), new token form with scopes. | UNSAFE: the generated token may show at the end (about 57-63s, not frame-checked). |
| video-f1d4a909 | 30s | Z.ai chat fixing the site (dark mode, logo), then the live site (landing, profile, quota 0/10). | No key seen. |
| video-fca6f291 | 9s | Supabase storage plus GitHub and Vercel tokens. | UNSAFE (tokens throughout). |
| video-2fb4ea6e | 48s | Not a phone clip: an earlier made Arabic explainer video (2020 server, AI, LLM vs Agent). | n/a |

## Update (Dec 7)
Correction: video-3a431357 was first listed as having no key. It does for about 5-12s (see row). Re-checked every place it is used: build.py/build2.py (preview v12/v13, from 27s and 42s) and section14.py (84-98s). Sections 6 and 7 do not use this file.
