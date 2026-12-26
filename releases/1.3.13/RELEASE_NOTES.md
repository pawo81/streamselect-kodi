# Direct Kodi favourites — Home Launcher 0.2.12 / Installer 1.3.13

- The Merkliste home button opens Kodi 21+ FavouritesBrowser (window 10060) directly. No TMDb/Trakt watchlist selection, login or duplicate store. Kodi's saved favourites remain unchanged and open their native targets. The old Favourites alias is removed in Kodi 21; all Home Launcher entry points use FavouritesBrowser.
- Installer bundles the exact updated launcher and no longer adds the redundant extensions shortcut to personal favourites. It does not delete existing entries. No changes to search, player, TMDb Helper, other dependencies or skin.
- Windows Kodi 21.3 live test in isolated portable profile: native favourite added via Kodi JSON-RPC for live TMDb series; Home > Merkliste opened window 10060, list showed one item with the correct title; clicking it opened the exact saved series season folder. Package checks confirmed the launcher is identical in installer and repository; Android/Shield not tested.
- Full installer 1.3.13 live update also succeeded; the existing native series favourite was preserved unchanged and no automatic tool shortcut was added.
