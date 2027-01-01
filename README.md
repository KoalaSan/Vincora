# Vincora

A private address book for Android: the contacts already on your phone, with favorites, search in every field, merging of duplicates and vCard import and export, with local contact storage and a dedicated GitHub updater.

**Development version**: 0.1.0 (versionCode 6)

Source code and releases: [KoalaSan/Vincora](https://github.com/KoalaSan/Vincora)

Based on [HKr Contacts](https://git.hnet.sh/hkr/contacts) v0.2.3, commit `4229db1c8f965f8bb5d9ed7052de4f0b5f598286` (copyright and history retained; GPL-3.0).

Vincora bug reports: [KoalaSan/Vincora](https://github.com/KoalaSan/Vincora/issues). The original project retains its own [upstream issues](https://github.com/legal-hkr/contacts/issues).

## Overview

Vincora shows and changes contacts kept in Android’s contact provider. Account sync remains the responsibility of your selected account apps, e.g. [DAVx⁵](https://www.davx5.com/) with CardDAV. Vincora itself only uses the network for its own GitHub release checks and downloads; it does not transmit the address book. No accounts of its own, ads, or analytics.

Appearance: the shared green/purple Material 3 palette, persisted System/Light/Dark/AMOLED themes, and opt-in Material You. Original contacts features are preserved.

Optional reports: Settings → Report a problem stores only bounded local technical crash summaries (no exception messages or contact data). The user can clear diagnostics, choose whether to include crash summaries, review the exact text, and then optionally open a GitHub issue draft in their browser. Nothing is automatically uploaded.

## Upstream screenshots (not verified Vincora screenshots)

<img src="metadata/en-US/images/phoneScreenshots/1.png" width="200"/> <img src="metadata/en-US/images/phoneScreenshots/2.png" width="200"/> <img src="metadata/en-US/images/phoneScreenshots/3.png" width="200"/> <img src="metadata/en-US/images/phoneScreenshots/4.png" width="200"/> <img src="metadata/en-US/images/phoneScreenshots/5.png" width="200"/> <img src="metadata/en-US/images/phoneScreenshots/6.png" width="200"/>

## Features

### List and search

- **Favorites**: At the top of the list, then the contacts under their letters, sorted by last name or by first name
- **Avatars**: Photos, or colored avatars with initials
- **Fast scroll**: A scroll thumb that shows the current letter
- **Search**: Names, nicknames, numbers, email addresses, companies and notes, with the match highlighted; numbers with or without the country code

### Contact page and editor

- **Quick actions**: Call, message and email in one tap, with one default number for calls and messages
- **Details**: Numbers, email addresses, addresses, websites, dates, relationships, messaging and SIP addresses, notes; touch and hold to copy
- **Editor**: Every kind of detail with your own labels, and a photo picked and cropped on the phone
- **Phone numbers**: Pick a country from a list to add its calling code and format the number the way it is written in that country
- **Create contact**: From other apps, such as the phone app
- **Undo**: Deleting takes effect at once and can be undone; contacts can be shared as a vCard file

### Accounts

- **Visibility**: Show or hide each account’s contacts; messaging apps’ accounts start hidden
- **Local contacts**: Kept only on the phone; they can be moved to an account, with Undo
- **Rejected changes**: When an account’s server doesn’t accept a change or a deletion, as with a read-only address book, the app says so

### Duplicates

- **Suggestions**: By a shared number or email address, never by a name alone
- **Merge**: Merge entries permanently into one contact, choosing what stays, or only join them
- **Not the same person**: These answers are kept by the phone’s contacts storage, not by the app

### Import and export

- **vCard import**: Versions 2.1, 3.0 and 4.0, opened from another app, shared, or picked, including the character sets of older phones; contacts already on the phone are marked, and an import can be undone
- **vCard export**: All contacts, or chosen accounts, to one file, with or without photos

### Widgets

- **Favorites**: Your favorite contacts with their photos, as many as fit in the widget; a tap opens the contact
- **Contact**: One person’s round photo and name with Call and Message buttons, from 1 × 1 up
- **Without a background**: Directly on the wallpaper, in your phone’s colors, updated whenever your contacts change

### Settings

- **List**: Sort order, name format, a company line, avatar colors
- **Backup and restore** of settings to a file you choose; contacts are never in it
- **Language**: English or Polish, independent of the system language; initial Spanish strings for appearance, updates and main settings (partial)

## Permissions

- **Contacts** (read and write): The contacts themselves
- **Internet**: only the app’s GitHub release metadata and APK downloads
- **Request install packages**: hand verified update APKs to Android’s installer with user confirmation

## Requirements

- Android 14 (API level 34) or higher

## Building

```bash
git clone https://github.com/KoalaSan/Vincora.git
cd Vincora
./gradlew assembleDebug
```

Set the Android SDK path in `local.properties` (`sdk.dir=…`) first. Unit tests run with `./gradlew test`.

## Contributing

Vincora changes and releases will be maintained at [KoalaSan/Vincora](https://github.com/KoalaSan/Vincora). The original project is independently maintained at [git.hnet.sh/hkr/contacts](https://git.hnet.sh/hkr/contacts); upstream issues and source remain available through its [read-only GitHub mirror](https://github.com/legal-hkr/contacts).

## Tech stack

- **Language**: Kotlin
- **Min SDK**: Android 14 (API 34), **target SDK**: API 37
- **UI**: Jetpack Compose with Material 3 Expressive
- **Data**: The system’s contacts provider (ContactsContract), DataStore
- **Phone numbers**: libphonenumber

## License

[GPL-3.0](https://www.gnu.org/licenses/gpl-3.0.en.html)

## Acknowledgments

- [Claude](https://claude.ai) by Anthropic – AI assistant that provided valuable support during the development process, helping with code implementation, architecture decisions, and documentation
