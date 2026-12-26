# StreamSelect Installer 1.3.12

- Bundle, install and enable original repository.jurialmunkey 3.8; preserve newer complete installed versions.
- Keep bundled TMDb Helper 6.20.7 as offline baseline. Existing newer helper remains unchanged. To switch update origin, use Kodi Add-on Information > Versions > jurialmunkey Alpha Repository. Kodi global update rules unchanged.
- No changes to search, player configuration, skin or other bundled dependencies.

## Verification

- Kodi 21.3 Windows, isolated portable instance: full installer run completed, last-install.json success=true, active skin StreamSelect, no skin warning. Repository 3.7 disabled before installation; 3.8 enabled afterwards. Existing TMDb Helper 6.22.7 and jurialmunkey module 0.2.40 retained. Kodi Addons33.db confirmed developer index contains TMDb Helper 6.22.9 and module 0.2.41. Unknown sources setting remained false. A pre-existing optional favourite creation warning did not affect installation.
- Package integrity, Python compilation, repository XML and checksum verified. Prior transaction tests covered fresh installation, upgrade, idempotency, rollback and preserving newer installed repository.
- Initial Windows test using an artificially deep temporary path failed due to OS path-length limit; repeated with shorter isolated path successfully. Shield/Android live test not performed.
