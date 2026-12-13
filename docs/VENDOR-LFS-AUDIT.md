# Phone (2) vendor Git LFS audit

**Pinned repository:** [Szmazwidi/android_vendor_nothing_Pong](https://github.com/Szmazwidi/android_vendor_nothing_Pong)  
**Pinned commit:** `98f9d0c45cc65c85700b5c4d060d40f212777ade`

The pinned Git tree is complete in GitHub's recursive tree response (`truncated=false`). Its `.gitattributes` declares six explicit proprietary camera-library paths as Git LFS-managed. The corresponding Git blobs are valid Git LFS pointer files; only pointer text was inspected.

| File | LFS SHA-256 | Payload size |
|---|---|---:|
| `libarcsoft_super_night_raw.so` | `1cbc0fc182308bd32f2372737929e3a2de43d1b779a8f9b74663f3279e63ce77` | 62,119,440 B |
| `libarcsoft_t_hdr_raw.so` | `6d936dc549089047337e19c169d542b748d15a99be0f9551af47c3e7e0d7a095` | 87,802,216 B |
| `libarcsoft_t_hdr_raw_front.so` | `d949a0df4df699a782273962051c0f0fcfc82e27d4dd0ee3bf733f5fe0f9607e` | 71,232,248 B |
| `libarcsoft_turbo_fusion_raw_portrait_super_night.so` | `b4ba81ed3966ef1ea8a048b258a5c11023c7e548506f7a175d1f2743231348f1` | 57,703,872 B |
| `libarcsoft_turbo_fusion_raw_super_night.so` | `44a1e9ab4bc1b71230f00595456159562684f00af7411e505185776ce33954e4` | 69,479,704 B |
| `libmorpho_RawDeepDenoise.so` | `6704ae47162005066c17488c5755642ec1c5409d73d288cb16c4e63038d496f0` | 88,225,464 B |

Total LFS payload size declared by these six pointers: **436,562,944 bytes (about 416.3 MiB)**.

The pinned vendor `Pong-vendor.mk` references all six libraries in its `PRODUCT_PACKAGES` list, so these are not merely unused files in the repository: they are declared vendor build dependencies. The root of the pinned vendor tree has no `LICENSE`, `COPYING` or `NOTICE` file. This does not rule out separate upstream terms, but no redistribution grant was found in those root-level files. Do not copy these blobs into this project or publish them in a ROM until their provenance and redistribution rights are established. [Pinned vendor makefile](https://github.com/Szmazwidi/android_vendor_nothing_Pong/blob/98f9d0c45cc65c85700b5c4d060d40f212777ade/Pong-vendor.mk).

## Automated check

The six pointer contents and their OID/size fields were inspected from Git blob objects at the pinned vendor commit. To keep CI independent of GitHub's unauthenticated REST API rate limits, the workflow uses the six reviewed, immutable pointer records above.

`scripts/verify_vendor_lfs_metadata.py`:
1. Fetches only the pinned `.gitattributes` text file from the immutable vendor commit.
2. Confirms all six expected proprietary paths remain declared with `filter=lfs`.
3. Sends one Git LFS batch `operation=download` metadata request containing the six pinned OIDs and sizes.
4. Checks that every object receives a download action, without printing or following its signed URL.
5. Never downloads an LFS payload.

A successful batch response proves that the LFS service advertises a download action for each pointer at check time. It does **not** verify the downloaded payload bytes against the OID, prove long-term availability, or grant redistribution rights. The binary blobs remain proprietary vendor dependencies unless their terms establish otherwise.

The metadata-only check passed in [workflow run 49150831585](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49150831585): all six pointer files were valid and the Git LFS batch endpoint returned download actions for all six objects. The workflow did not download any of the 436,562,944 payload bytes. This is an availability signal only; it does not verify payload checksums or licensing.
