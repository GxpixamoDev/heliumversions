![A Helium airship approaches the mountain landing](media/airship.png)

# Helium game versions

The **Versions** tab in [Helium Client](https://github.com/GxpixamoDev/HeliumClient) installs the native game builds published here. If you are installing Helium for the first time, start with the [Windows, macOS or Linux desktop download](https://github.com/GxpixamoDev/HeliumClient/releases).

## Choose a build

1. Open **Versions** in the launcher. **In use** marks the game you are playing.
2. Pick a build and choose **Install**. The launcher verifies the package for your system.
3. Return to **Home**, select the instance and press **Play**. Use **Update launcher** in the sidebar to update the app separately.

![Helium Versions with the current build and earlier builds available to install](media/versions.png)

## Release files

| File | Purpose |
| --- | --- |
| [versions.json](versions.json) | Game builds for the Versions tab |
| [launcher.json](launcher.json) | Signed launcher update manifest |
| [release-key.pub](release-key.pub) | Ed25519 public key for release verification |
| [Version folders](versions/) | Per-release notes, desktop tags and signed checksum lists |

Game archives cover Linux x86-64, Windows x64 and macOS Apple Silicon. The launcher checks the tag and signed checksums before installing a game. See the [releases](https://github.com/GxpixamoDev/heliumversions/releases) and [source licenses](https://github.com/GxpixamoDev/HeliumClient/blob/main/LICENSE.md).

## Publishing a version

Build and publish the matching desktop release in HeliumClient. In this repository, commit a `versions/helium-<version>/` directory with the release notes in `README.md`, the desktop release tag in `desktop-tag`, and the signed `SHA256SUMS` and `SHA256SUMS.sig` files. Push the matching `helium-<version>` tag on that commit. The workflow verifies all three downloads, publishes them here and updates the launcher index. A desktop preview produces a game preview.
