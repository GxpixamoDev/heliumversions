# Helium versions

The Helium launcher uses this repository’s [releases](https://github.com/GxpixamoDev/heliumversions/releases) to list, install and update native game versions. The desktop launcher, installers, build instructions and source are in [HeliumClient](https://github.com/GxpixamoDev/HeliumClient/tree/helium-desktop).

The launcher reads `versions.json` directly from this repository. The release workflow updates the index after the signed game packages are available.

Each release includes the native Linux x64, Windows x64 and Apple Silicon game packages, a SHA-256 checksum list and its Ed25519 signature. The launcher verifies the tag and checksum list using its built-in public key before installing a package. Each release links to the corresponding source commit. Original Helium components use MIT and the Horizon-derived engine uses LGPL-3.0-or-later.

## Publishing a version

Build and publish the matching desktop release in HeliumClient. In this repository, commit a `versions/helium-<version>/` directory with the release notes in `README.md`, the desktop release tag in `desktop-tag`, and the signed `SHA256SUMS` and `SHA256SUMS.sig` files. Push the matching `helium-<version>` tag on that commit. The workflow verifies all three downloads, publishes them here and updates the launcher index. A desktop preview produces a game preview.
