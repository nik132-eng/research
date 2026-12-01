# 05. Many houses under one app, each with its own link and login

This answers the immediate question: one deployed application, many houses inside it, each house at its own link, and each house visible only to the users you give a username and password to.

## What it looks like

```
https://<your-app>/                    landing page (public)
https://<your-app>/login               login
https://<your-app>/h/sharma-ahmedabad  house 1 (only its users)
https://<your-app>/h/patel-vadodara    house 2 (only its users)
https://<your-app>/admin               you: create houses, users, upload bundles
```

A user who opens `/h/patel-vadodara` without access gets the login page or "no access". Logging in to one house never reveals another house.

## Why the current site cannot do this as is

1. The viewer loads from fixed paths: `BASE = '/house/'`, `/basis/`, `/draco/` in `viewer/src/main.js`. There is room for one house only.
2. The house files sit in `viewer/public/house/`. Anything in `public/` is downloadable by anyone who guesses the URL, so a login page in front would not protect the model.
3. There is no database of users or houses.

## Target design

### Pieces

| Piece | Choice | Notes |
|---|---|---|
| App | Next.js (App Router) on Vercel | Hosts login, admin, and the viewer page |
| Viewer | Current three.js viewer, loaded on `/h/[slug]` | Reads its asset base from the page, not a constant |
| House files | Private object storage, one folder per house and version: `houses/<slug>/v<n>/house.glb`, `lm/*`, `tex/*`, `plan.json` | Vercel private Blob, S3 or R2 |
| Shared decoders | `/basis/`, `/draco/` stay public (they are generic libraries, no house data) | |
| Database | PostgreSQL + Prisma | Users, houses, access |
| Login | Email/username + password, hashed with argon2 or bcrypt, httpOnly session cookie | Rate-limit login attempts |

### Data model (Prisma)

```prisma
model User {
  id           String   @id @default(cuid())
  username     String   @unique
  passwordHash String
  role         Role     @default(VIEWER)   // ADMIN for you
  access       HouseAccess[]
  createdAt    DateTime @default(now())
}

model House {
  id            String   @id @default(cuid())
  slug          String   @unique          // "sharma-ahmedabad"
  name          String
  activeVersion Int      @default(1)
  status        HouseStatus @default(DRAFT) // DRAFT, BUILDING, READY, ARCHIVED
  access        HouseAccess[]
  createdAt     DateTime @default(now())
}

model HouseAccess {
  userId    String
  houseId   String
  expiresAt DateTime?                     // optional: time-limited access
  user      User  @relation(fields: [userId], references: [id])
  house     House @relation(fields: [houseId], references: [id])
  @@id([userId, houseId])
}

enum Role { ADMIN VIEWER }
enum HouseStatus { DRAFT BUILDING READY ARCHIVED }
```

### How a file request is protected

1. The browser opens `/h/sharma-ahmedabad`. The server checks the session and `HouseAccess`. No access means a redirect to `/login?next=/h/sharma-ahmedabad`.
2. The page passes the viewer an asset base such as `/api/h/sharma-ahmedabad/asset/`.
3. Each asset request (`house.glb`, lightmaps, textures) goes to that route. The route checks the session and access again, then either streams the file from private storage or redirects to a short-lived signed URL. Vercel's guide describes this pattern: check the user's session before calling `get()` to get per-user access control ([Vercel guide](https://vercel.com/kb/guide/vercel-blob-nextjs)). Private blobs are served through a Function route, not a direct URL ([Vercel docs](https://vercel.com/docs/storage/vercel-blob/public-storage)).
4. Signed URLs expire in minutes, so a copied link stops working.

Honest limit: anyone who can view a house can save the files their browser downloads. Login stops strangers, not a determined viewer. That is normal for any web 3D viewer.

### Viewer changes (small)

- `const BASE = '/house/'` becomes `const BASE = document.body.dataset.assetBase` (set by the page).
- `fetch(BASE + f)` and the loaders already use `BASE`, so most paths follow automatically.
- `/basis/` and `/draco/` stay as they are.
- The share link keeps working: `/h/<slug>#p=...`.

### Admin flow (you)

1. Create the house: name, slug.
2. Upload the bundle produced by `tools/pack_assets.mjs` (zip of `house/`), which becomes version 1.
3. Create users and grant each one access to one or more houses.
4. Send the user the link and their credentials.
5. To update a house, upload v2 and switch `activeVersion`. Roll back by switching back.

## Two ways to start

### Option A: quick, within days (good for a handful of houses)

- Keep the current Vite viewer. Add a Vercel Edge Middleware that matches `/h/:slug/*` and checks HTTP Basic Auth against a per-house username and password kept in Edge Config or environment variables (hashed).
- Copy each house into `public/h/<slug>/house/`. The middleware guards the whole `/h/<slug>/` prefix, including its files.
- Limits: one shared login per house, no user accounts, a redeploy for each new house, and the browser's built-in login box.

### Option B: proper, about 1 to 2 weeks (recommended)

- The Next.js app with the database, login page, admin screens and private storage described above.
- It is also the base of the SaaS in doc 06, so the work is not thrown away.

Recommendation: go straight to **Option B** unless you need to share a house this week. Option A is a stopgap you will replace.

## Build steps for Option B

1. Create the Next.js app (new repo, or `apps/web` in a monorepo with the viewer in `packages/viewer`).
2. Add Prisma, PostgreSQL (Neon, Supabase, or your RDS) and the schema above.
3. Add login (Auth.js credentials provider or your own NestJS auth) and an `ADMIN` seed user.
4. Make the viewer's asset base configurable; move it into the app as a client component on `/h/[slug]`.
5. Asset route `/api/h/[slug]/asset/[...path]` with the access check, backed by private Blob or S3.
6. Admin pages: houses, versions upload, users, access grants.
7. Move the current house in as the first house; check it works on the Nord CE2 Lite.
8. Connect the project to GitHub so every merge deploys; add the real-phone test.

## Security checklist

- Passwords hashed (argon2id or bcrypt), never stored or logged in plain text.
- Login rate limit and lockout after repeated failures.
- Session cookie: `httpOnly`, `secure`, `sameSite=lax`.
- Every asset request checks access, not only the page.
- House slugs are not secrets; access control is the protection.
- Admin routes check `role = ADMIN` on the server.
- Audit log: who opened which house and when (useful for clients).
