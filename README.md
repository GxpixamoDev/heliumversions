# Helium versions

The Helium launcher uses this repository’s [releases](https://github.com/GxpixamoDev/heliumversions/releases) to list, install and update native game versions. The desktop launcher, installers, build instructions and source are in [HeliumClient](https://github.com/GxpixamoDev/HeliumClient/tree/helium-desktop).

The launcher reads `versions.json` directly from this repository. The release workflow updates the index after the signed game packages are available.

Each release includes the native Linux x64, Windows x64 and Apple Silicon game packages, a SHA-256 checksum list and its Ed25519 signature. The launcher verifies the tag and checksum list using its built-in public key before installing a package. Each release links to the corresponding source commit. Original Helium components use MIT and the Horizon-derived engine uses LGPL-3.0-or-later.
