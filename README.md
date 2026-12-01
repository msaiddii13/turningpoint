# Turning Point | نقطة تحول

Arabic-first bilingual prototype: 11 pages × 2 languages, 41 proposed training programs, a sample 2027 calendar and five interactive tools.

## Preview (no install)
Open `preview.html` in a regular browser. It contains all assets, content and navigation; no internet is required. Arabic is default; select EN to switch to English. Hash routes are intentional for the standalone preview. Quiz results and plans are saved locally where the browser permits. Use Print / Save PDF in the IDP tool.

## Run the Next.js project
Requires Node 20.9+ (Node 22 recommended) and npm registry access. From the extracted project root:

```sh
npm install
npm run build
npm run start
```
For development use `npm run dev`. Open http://localhost:3000, which redirects to `/ar`. The `prebuild` and `predev` scripts regenerate the route HTML and standalone preview from shared content. No environment variables, database or paid services required. **Installation/build could not be verified in the authoring environment: npm DNS returned EAI_AGAIN.** The standalone preview was tested independently.

## Deploy to Vercel
1. Extract the ZIP. Open a terminal inside the folder containing `package.json`.
2. Create an empty GitHub repository. Run `git init`, `git add .`, `git commit -m "Initial Turning Point prototype"`, `git branch -M main`, `git remote add origin YOUR_REPOSITORY_URL`, `git push -u origin main`.
3. In Vercel, select Add New → Project and import that repository. Choose Next.js framework preset; root directory `.`; standard install/build commands. No environment variables are required.
4. Verify `/ar`, `/en`, program filtering and the demo contact route after deployment. Add the real domain and enable indexing only after content approval; `robots.ts` intentionally blocks crawling during prototype review.

## Structure
- `app/[locale]/[[...slug]]/`: localized server-rendered route shell and per-page metadata.
- `app/api/contact/route.ts`: validates demo submissions, does not persist or deliver them.
- `content/data.json`: editable bilingual catalog and source content; `content/pages.json` generated route markup.
- `public/render.js`, `public/site.js`, `public/site.css`: shared renderer, interactions and design system.
- `public/brand/`: supplied logo crops and branded favicon/OG art.
- `scripts/generate.cjs`: reproducible offline rendering.
- `docs/`: source inventory, research, design and QA; `DECISIONS.md`: limitations and decisions.

## Before production
Verify training license and accreditations, founder claims, proposed programs and availability, English translation, publication rights, privacy terms, real contact information, photography, and domain. Implement approved form delivery with consent and retention policy. Run `npm run typecheck`, deployment build, full accessibility and Lighthouse testing, and a security review. No real partner, price or event claims are made. Prototype form submissions do not send an email.
