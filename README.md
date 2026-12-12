# LyVee

Shared household organizer for families and close groups. Tasks, calendar, trips, documents, and expense splits stay in sync in one app.

## Tech stack

- **Expo SDK 58** / React Native 0.88 / React 19
- **Expo Router** (file-based navigation)
- **Firebase** (Auth + Firestore)
- **Expo Notifications** (push reminders)
- **EAS** for development, preview, and store builds

## Features

- Sign in with email/password, **Google**, or **Sign in with Apple** (iOS)
- Groups with invite codes and member roles
- Home dashboard for overdue items, upcoming plans, and unsettled balances
- Unified items: tasks, activities, and documents (with expiration reminders)
- Shared calendar with recurrence and visibility controls
- Trips with itineraries and trip-linked expenses
- Expense groups: splits, balances, and settle-up
- Comments, mentions, and push reminders
- In-app account deletion request

## Getting started

### 1. Install dependencies

```bash
npm install
```

### 2. Configure environment

Copy `.env.example` to `.env` and fill in Firebase (and Google Sign-In client IDs if you use Google auth):

```bash
cp .env.example .env
```

### 3. Deploy Firestore rules / indexes

```bash
npm run deploy:firebase
```

Or deploy only rules/indexes from the Firebase Console using `firestore.rules` and `firestore.indexes.json`.

### 4. Run locally

```bash
npm start
```

Use a **development or preview EAS build** for Google Sign-In and full native behavior. Expo Go does not cover every native module this app uses.

### Store builds

```bash
npm run build:all          # production iOS + Android
npm run submit:ios
npm run submit:android
```

## Project structure

```
app/                    # Expo Router screens
  (auth)/               # Login, signup, legal screens
  (app)/                # Signed-in app (tabs + stacks)
    (tabs)/             # Home, calendar, trips, expenses, groups, settings
    item/ trip/ expense/ group/
src/
  components/           # Shared UI
  constants/            # Theme, legal copy, store URLs
  context/              # App / auth providers
  services/             # Firestore & domain logic
  types/                # TypeScript models
docs/                   # Store listing drafts, Privacy / Support / Account deletion
```

## Legal / store docs

Public listing copy lives under `docs/` (markdown) and `docs/word/` (Word exports). Regenerate Word files with:

```bash
python scripts/generate_store_legal_docs.py
```

Publish shareable https links (Google Docs or similar) for Privacy, Terms, Support, and Account Deletion before store submission.

## License

Private — all rights reserved.
