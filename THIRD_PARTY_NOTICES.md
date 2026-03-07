# Third-Party Notices — ADAAD
**Maintained by:** Innovative AI LLC
**Last updated:** 2026-03-07
**Classification:** Public — Compliance

This file documents all third-party components incorporated into or used by
ADAAD. Use of these components does not grant any rights to the proprietary
ADAAD architecture, governance framework, agent configurations, or any other
Innovative AI LLC intellectual property (see `LICENSE` and `NOTICE`).

---

## Python Runtime Dependencies

### Direct (production pinned — `requirements.server.txt`)

| Package | Version | License | Repository |
|---|---|---|---|
| `fastapi` | 0.135.1 | MIT | https://github.com/fastapi/fastapi |
| `uvicorn` | 0.41.0 | BSD-3-Clause | https://uvicorn.dev |
| `anthropic` | 0.84.0 | MIT | https://github.com/anthropics/anthropic-sdk-python |
| `PyYAML` | 6.0.3 | MIT | https://pyyaml.org |
| `PyNaCl` | 1.6.2 | Apache-2.0 | https://github.com/pyca/pynacl |

### Key Transitive Dependencies

| Package | Version | License | Repository |
|---|---|---|---|
| `starlette` | 0.52.1 | BSD-3-Clause | https://github.com/encode/starlette |
| `pydantic` | 2.12.5 | MIT | https://github.com/pydantic/pydantic |
| `pydantic-core` | 2.41.5 | MIT | https://github.com/pydantic/pydantic-core |
| `anyio` | 4.12.1 | MIT | https://anyio.readthedocs.io |
| `httpx` | 0.28.1 | BSD-3-Clause | https://github.com/encode/httpx |
| `httpcore` | 1.0.9 | BSD-3-Clause | https://github.com/encode/httpcore |
| `h11` | 0.16.0 | MIT | https://github.com/python-hyper/h11 |
| `sniffio` | 1.3.1 | Apache-2.0 / MIT | https://github.com/python-trio/sniffio |
| `jiter` | 0.13.0 | MIT | https://github.com/pydantic/jiter |
| `annotated-types` | 0.7.0 | MIT | https://github.com/annotated-types/annotated-types |
| `certifi` | 2026.1.4 | MPL-2.0 | https://github.com/certifi/python-certifi |
| `idna` | 3.11 | BSD-3-Clause | https://github.com/kjd/idna |
| `typing-extensions` | 4.15.0 | PSF-2.0 | https://github.com/python/typing_extensions |
| `cffi` | 2.0.0 | MIT | https://cffi.readthedocs.io |
| `cryptography` | 46.0.5 | Apache-2.0 OR BSD-3-Clause | https://github.com/pyca/cryptography |
| `distro` | 1.9.0 | Apache-2.0 | https://github.com/python-distro/distro |
| `packaging` | 26.0 | Apache-2.0 OR BSD-2-Clause | https://github.com/pypa/packaging |
| `urllib3` | 2.6.3 | MIT | https://github.com/urllib3/urllib3 |

---

## Android / Kotlin Dependencies

### AndroidX & Jetpack Compose

| Library | Version | License | Repository |
|---|---|---|---|
| `androidx.core:core-ktx` | 1.12.0 | Apache-2.0 | https://developer.android.com/jetpack/androidx |
| `androidx.lifecycle:lifecycle-runtime-ktx` | 2.7.0 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/lifecycle |
| `androidx.activity:activity-compose` | 1.8.2 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/activity |
| `androidx.compose.ui:ui` | BOM 2024.02.00 | Apache-2.0 | https://developer.android.com/jetpack/compose |
| `androidx.compose.ui:ui-graphics` | BOM 2024.02.00 | Apache-2.0 | https://developer.android.com/jetpack/compose |
| `androidx.compose.ui:ui-tooling-preview` | BOM 2024.02.00 | Apache-2.0 | https://developer.android.com/jetpack/compose |
| `androidx.compose.material3:material3` | BOM 2024.02.00 | Apache-2.0 | https://developer.android.com/jetpack/compose/designsystems/material3 |
| `androidx.compose.material:material-icons-extended` | BOM 2024.02.00 | Apache-2.0 | https://developer.android.com/jetpack/compose |
| `androidx.navigation:navigation-compose` | 2.7.6 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/navigation |
| `androidx.lifecycle:lifecycle-viewmodel-compose` | 2.7.0 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/lifecycle |
| `androidx.lifecycle:lifecycle-runtime-compose` | 2.7.0 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/lifecycle |
| `androidx.datastore:datastore-preferences` | 1.0.0 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/datastore |
| `androidx.work:work-runtime-ktx` | 2.9.0 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/work |
| `androidx.room:room-runtime` | 2.6.1 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/room |
| `androidx.room:room-ktx` | 2.6.1 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/room |
| `androidx.security:security-crypto` | 1.1.0-alpha06 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/security |

### Networking

| Library | Version | License | Repository |
|---|---|---|---|
| `retrofit2:retrofit` | 2.9.0 | Apache-2.0 | https://github.com/square/retrofit |
| `retrofit2:converter-gson` | 2.9.0 | Apache-2.0 | https://github.com/square/retrofit |
| `okhttp3:okhttp` | 4.12.0 | Apache-2.0 | https://github.com/square/okhttp |
| `okhttp3:logging-interceptor` | 4.12.0 | Apache-2.0 | https://github.com/square/okhttp |

### Security & Cryptography

| Library | Version | License | Repository |
|---|---|---|---|
| `org.bouncycastle:bcprov-jdk18on` | 1.77 | MIT | https://www.bouncycastle.org |
| `org.bouncycastle:bcpkix-jdk18on` | 1.77 | MIT | https://www.bouncycastle.org |

### Concurrency & UI

| Library | Version | License | Repository |
|---|---|---|---|
| `kotlinx-coroutines-android` | 1.7.3 | Apache-2.0 | https://github.com/Kotlin/kotlinx.coroutines |
| `vico:compose-m3` | 1.13.1 | Apache-2.0 | https://github.com/patrykandpatrick/vico |

### Build Toolchain

| Tool | Version | License | Repository |
|---|---|---|---|
| `com.android.tools.build:gradle` | 8.3.0 | Apache-2.0 | https://developer.android.com/studio/releases/gradle-plugin |
| `kotlin-gradle-plugin` | 1.9.22 | Apache-2.0 | https://kotlinlang.org |
| `com.google.gms:google-services` | 4.4.1 | Apache-2.0 | https://developers.google.com/android/guides/google-services-plugin |

### Test (not bundled in release)

| Library | Version | License | Repository |
|---|---|---|---|
| `junit:junit` | 4.13.2 | EPL-1.0 | https://junit.org/junit4 |
| `org.mockito:mockito-core` | 5.10.0 | MIT | https://github.com/mockito/mockito |
| `androidx.test.ext:junit` | 1.1.5 | Apache-2.0 | https://developer.android.com/jetpack/androidx/releases/test |
| `androidx.test.espresso:espresso-core` | 3.5.1 | Apache-2.0 | https://developer.android.com/training/testing/espresso |

---

## License Summary

All third-party components used in ADAAD are permissively licensed (MIT,
Apache-2.0, BSD variants, MPL-2.0, PSF). No GPL, AGPL, SSPL, or
copyleft-incompatible components are present in the production runtime.

Components used only at test time (JUnit, Mockito, Espresso) are not
distributed in production builds and do not affect the license profile of
deployed artifacts.

---

## Updates

This file is reviewed and updated:
- On any change to `requirements.server.txt`
- On any change to `android/app/build.gradle`
- As part of the annual IP governance review cycle (see
  `governance/policies/ip-and-licensing-policy.md`)
