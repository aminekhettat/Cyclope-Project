# Viet-Anâ€™s guide to the GEN 3 ESP32-S3 camera

Viet-An, start with a simple question. If a red light appears near the left edge of the camera image, can the phone still see it? First identify the camera. The reviewed JPEG setup can work with an OV3660 but fails on a GC2145. When JPEG capture succeeds, the answer depends on which URL the phone uses. This guide shows how to keep the whole scene, check the cost on the board and give the next student reproducible evidence.

## Scope and evidence

This is a documentation-only review of [756007d](https://github.com/aminekhettat/Cyclope-Project/commit/756007d9e6e87e9ba475547e8f61445663f08558) on CYCLOPE_GEN3_ESP32CAMSW. The Git author is VOVIET-AN. All line numbers refer to that revision. No firmware fix, workflow change, deployment or device measurement is included.

- [Camera sketch](../../02-Embedded/01-Software/ESP32Cam_Cyclope_III/esp32_s3_ai_camera_vv/esp32_s3_ai_camera_vv.ino), [quality notes](../../02-Embedded/01-Software/ESP32Cam_Cyclope_III/QUALITE.md), [build wrapper](../../02-Embedded/01-Software/ESP32Cam_Cyclope_III/scripts/quality.py), [toolchain](../../02-Embedded/01-Software/ESP32Cam_Cyclope_III/toolchain.json) and [workflow](../../.github/workflows/esp32cam-firmware-ci.yml).
- Evidence comes from source inspection, Git history, independent coordinate arithmetic, the original CI reports and linked ELF, and the matching Espressif package. No camera, Wi-Fi, TLS session, phone inference or optical angles were measured. A separate local HTTPS-only experiment is outside this PR. Its source checks do not qualify the firmware.
- Product target: every image leaving the board is a complete 640 Ã— 640 JPEG over authenticated HTTPS. Preserve the full XGA view and its proportions. Support a configurable 1â€“10 frames per second (fps). Ten fps is a test target.

## 1. Follow one frame before changing code

### Identify the camera before choosing a format

Compare the [DFR1154 V1.1 schematic](https://dfimg.dfrobot.com/62d52567aa9508d63a4247a1/wikien/62f7850198e513d61ce2e02ecde3eb42.pdf) with [DFRobotâ€™s 5.3 example](https://github.com/DFRobot/DFR1154_Examples/blob/master/5.3%20CameraWebServer/source%20code/5_3/5_3.ino) and sketch lines 20â€“39. The sketch matches the example: D0 through D7 use GPIO 16, 18, 21, 17, 14, 7, 6, 4 in that order. XCLK is 5, VSYNC 1, HREF 2, PCLK 15, SCCB data 8 and clock 9. PWDN and reset are âˆ’1. Matching wires alone cannot identify the sensor.

| Module | Maximum sensor raster | First format to try on a dedicated bench |
|---|---|---|
| OV3660 | 2048 Ã— 1536 | Native JPEG, initially XGA for the quality path |
| GC2145 | 1600 Ã— 1200 | RGB565 as in DFRobotâ€™s GC2145 branch, or supported YUV422 after checking packing |

1. Check the module marking and board revision. Compare the [sensor list](https://github.com/espressif/esp32-camera#supported-sensor) and [driver format check](https://github.com/espressif/esp32-camera/blob/master/driver/esp_camera.c) against your installed version. GC2145 lacks native JPEG. The driver rejects a JPEG request for a sensor without JPEG support. In this case the reviewed sketch can fail before Wi-Fi starts.
2. If identity is uncertain, use an isolated diagnostic build with a common supported low-resolution RGB565 mode first. Preserve the esp_err_t from esp_camera_init and log the numeric value and esp_err_to_name. On failure stop camera use and check power, connector orientation, SCCB, clock and requested format. Do not silently switch formats or send raw bytes.
3. After successful initialisation, check esp_camera_sensor_get() for null, read id.PID and compare with OV3660_PID or GC2145_PID. Check that set_vflip exists and its return is zero. Stop on an unknown model or failed setup. Select the corresponding capture profile on a clean restart. Check fb->format, dimensions and length on every frame. Verify the four labelled corners and red/blue patches.
4. For GC2145, bypass the JPEG parser and decoder. Validate stride and byte order, filter RGB channels or correctly sited YUV planes, pad and encode **once**. Never average packed RGB565 words. Use the same secure output validator as for OV3660. Test for lost lines under Wi-Fi load. A full XGA 16-bit input costs 1,572,864 bytes before output buffers.

### What the reviewed sketch does if JPEG initialisation succeeds

Lines 57â€“94 configure the DFR1154 pin map, 20 MHz XCLK, JPEG, XGA 1024 Ã— 768, camera quality parameter 5, one PSRAM frame buffer and CAMERA_GRAB_WHEN_EMPTY. VGA is commented out. Line 546 requests a vertical flip. Check the sensor pointer and return value, log the sensor model and actual JPEG dimensions, and verify orientation with a labelled asymmetric chart. A vertical flip differs from a 180Â° rotation. There is no explicit software rotation or horizontal mirror. Sensor windowing and lens coverage cannot be inferred from frame dimensions alone.

| Request on the reviewed branch | Code | Response |
|---|---|---|
| HTTP GET /capture | 174â€“197, 571 | Original 1024 Ã— 768 JPEG |
| HTTP GET /stream | 200â€“249, 572 | Original XGA JPEGs in multipart MJPEG |
| HTTPS GET /stream | 153â€“160, 457â€“529 | Centre 640 Ã— 640 JPEGs |
| HTTPS GET /capture | 134â€“170 | No registered route despite the introductory comment |
| GET / | 97â€“108 | Text only |

The old HTTPS sender at 393â€“455 is inside a block comment. The active sender calls cropAndEncodeJPEG at 480. It rejects unexpected dimensions, decodes to little-endian RGB565, copies rows, then compresses again at quality 60 with 4:2:0 chroma subsampling. The two quality scales are different. On capture or conversion failure it waits and retries without sending the original. A chunk error ends the stream. HTTP is an independent bypass.

### Check the arithmetic yourself

At 323â€“335 the first source column is (1024 âˆ’ 640) / 2 = 192 and the first row is (768 âˆ’ 640) / 2 = 64. Every destination row y copies 640 pixels starting at source index (y + 64) Ã— 1024 + 192. An independent calculation checked both ends of all 640 rows. Columns 192â€“831 and rows 64â€“703 survive. A light at (100, 200) disappears.

- Width retained: 62.5%. Height retained: 83.33%. The centre keeps 409,600 of 786,432 samples. It discards 376,832, or 47.92% of the XGA image area. This gives no angular field of view.
- There is no geometric stretch or padding in that copy. Adding (192, 64) restores coordinates of surviving points only. Stretching XGA straight to 640 Ã— 640 would use unequal factors 0.625 and 0.8333, turning a circle into a tall ellipse.

## 2. Build the quality-first path

For OV3660 keep the high-resolution XGA camera JPEG. For GC2145 prefer XGA RGB565 or verified YUV if capture remains reliable. Apply a filtered 5/8 reduction on both axes to 640 Ã— 480. Put the result in rows 80â€“559 of a 640 Ã— 640 canvas. Fill rows 0â€“79 and 560â€“639 with the same neutral colour used during training. Confirm that colour with the vision team. The bands contain 102,400 pixels, or 25% of the canvas. All XGA regions contribute to the view, although fine detail can be lost when reducing resolution.

Suggested control flow, in pseudocode:

```text
acquire one camera frame under a release guard
validate format and XGA dimensions against the selected sensor profile
if native JPEG, validate header and decode
otherwise validate the uncompressed pixel layout
reduce with a verified low-pass filter to 640 Ã— 480
release the camera frame once its data is no longer needed
compose 80 neutral rows, 480 image rows, 80 neutral rows
encode one bounded JPEG and verify its dimensions and length
publish only a successful 640 Ã— 640 result to the secure sender
on any error release owned buffers, count the cause and drop the frame
```

1. **Make a reference first.** On a host decode the same JPEG or unpack the same raw frame, apply area averaging and pad. For each output pixel weight the input pixels by overlap with its 1.6 Ã— 1.6 source footprint. Compare a separable fixed-point implementation using precomputed weights and widened accumulators. Round once, clamp channels and test uniform colours, impulses, checkerboards and borders. Compare before JPEG encoding to isolate filtering from compression.
2. **Measure the integrated shortcut.** The [Arduino ESP32-S3 4.0.0 package](https://github.com/espressif/arduino-esp32/releases/download/4.0.0/esp32s3-libs-4.0.0.zip) already supplies espressif__esp_new_jpeg. Its headers and symbols appear in the original build. Avoid adding a second wrapper with conflicting headers. Start with DEFAULT_JPEG_DEC_CONFIG(), set scale.width = 640 and scale.height = 480, leave clipper disabled and rotation zero, and set block_enable = false. Use jpeg_dec_open, jpeg_dec_parse_header, jpeg_dec_process and jpeg_dec_close. Validate output size, stride and byte order. The API accepts multiples of eight. Its name alone does not establish a particular anti-aliasing filter. Keep this shortcut only if it meets the filtered reference and detection criteria.
3. **Use a bounded streaming alternative if needed.** With block_enable = true the supplied decoder forbids scale and clipper and requires zero rotation. Decode 8 or 16 source lines according to the JPEG MCU, carry unfinished filter rows across boundaries, and scale in your own filter. Feed the encoder with jpeg_enc_get_block_size and jpeg_enc_process_with_block using the actual header contract. At 4:2:0 each 16-row strip gives five top strips, thirty image strips and five bottom strips. Assemble and validate the JPEG before sending headers. Compare against whole-frame output at every strip boundary.
4. **Compare formats.** RGB565 is compact but quantises red and blue to five bits and green to six. Test RGB888 and supported YUV paths against small red, amber and green lights. Check byte order before converting YUV. Compare quality 60 with higher settings and 4:2:0 with 4:2:2 where supported. Use labelled scenes and record bytes per frame, colour errors and recall. A second lossy encode can damage small coloured objects.
5. **Keep VGA as a benchmark.** VGA 640 Ã— 480 plus bands avoids software scaling. Verify its sensor window against XGA on a fixed mount. It may discard fine detail or change coverage. Sending XGA for phone-side resizing violates the output requirement.

### Budget the memory before choosing a variant

The current full RGB565 allocation is 1,572,864 bytes. The square copy is 819,200 bytes. Their overlap peaks at 2,392,064 bytes before camera, codec, Wi-Fi, TLS, task stacks and allocator overhead. The full RGB buffer is freed before the separate 819,200-byte JPEG allocation. Do not sum all three as simultaneous allocations.

A 640 Ã— 480 RGB565 intermediate uses 614,400 bytes. A padded RGB565 canvas uses 819,200 bytes. With compatible contiguous output, decode into its aligned row-80 address after checking capacity. A 16-row RGB565 output strip uses 20,480 bytes and a 1024-wide input strip uses 32,768 bytes. Budget filter state and compressed output separately. Preallocate aligned buffers, check every return and release each resource exactly once. Track internal RAM and PSRAM separately with heap_caps_get_minimum_free_size and heap_caps_get_largest_free_block. The [DFR1154 board profile](https://wiki.dfrobot.com/dfr1154/) assumes 8 MB PSRAM. Confirm the actual board and allocation locations.

Allocate a bounded pool once per profile. Reuse padding, filter weights, row buffers and encoder output capacity. Reuse codec handles only when the pinned API permits another independent frame with reset state. Reinitialise on format changes or errors. Keep the camera frame until the decoder or raw filter finishes reading it. Keep encoded bytes until the last send completes. Measure open/close time and compare steady-state free memory and largest block before and after repeated reconnects.

### What the S3 can accelerate

The [ESP32-S3 datasheet, section on the CPU](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) describes the customised instruction set and 128-bit data bus. [Espressifâ€™s JPEG guide](https://developer.espressif.com/blog/2025/09/esp-new-jpeg-introduction/) describes a software codec using SIMD. Only the OV3660 path here starts with a camera JPEG. The S3 transforms pixels and encodes the output for both paths.

- Build for esp32s3 with the pinned core. Use the supplied S3 library and 16-byte aligned decoder output and encoder input, for example jpeg_calloc_align paired with jpeg_free_align. Check the linker map and the target nm tool for COL_DCT_128ASM, ROW_DCT_128ASM, IDCT_BLOCK_8_8_128ASM and yuv4442rgb565_le_asm. These routines exist in the package. Inspect the linked call path and time it on target to establish actual use.
- The bundled ESP-DL dl::image::ImageTransformer exposes set_src_img, set_dst_img, set_dst_img_border, set_bg_value and transform. Its nearest-neighbour path gates SIMD on CONFIG_PIE_V2_BOOST. In this package dl_define_private.hpp enables that flag for P4 or S31, excluding S3. Do not force it. Newer [ESP-DL sources](https://github.com/espressif/esp-dl/tree/master/esp-dl/vision/image) can differ. Nearest-neighbour can miss a tiny lamp. No verified vectorised area or bilinear resize is established here.
- For a custom filter, benchmark scalar fixed-point against supported S3 vector multiply-accumulate kernels only after checking alignment, tails and overflow. Compare each output channel to the reference, inspect generated target instructions and profile cycles on identical frames. Never infer speed from symbol presence.
- [ESP_NEW_JPEG benchmarks](https://components.espressif.com/components/espressif/esp_new_jpeg) report S3 VGA RGB565_LE decode around 17.90â€“20.46 fps for the listed input formats and mono-task RGB888 encode at 8.32 fps for VGA quality 60, 4:2:0. These separate measurements cannot predict XGA capture through square output and TLS.

## 3. Keep the phone, training and distance estimates consistent

[trainv11.py line 18](../../03-Vision/trainv11.py#L18) sets imgsz=640. This alone proves neither the training padding nor the deployed preprocessing. The Android and iOS folders on this branch contain no runnable mobile pipeline. The historical yolo_5_4.py under ESP32Cam/PCB_firmware/YOLO+Speech opens HTTP at line 37 and requests size 640 at line 64. Raspberry scripts also use HTTP. Treat these as migration clues. Verify the actual client in its own branch.

For continuous box edges in the oriented XGA image use xâ€² = 0.625x and yâ€² = 0.625y + 80. For example (512, 384) maps to (320, 320). Clip predictions to the image rectangle [0,640) Ã— [80,560), discard empty boxes and invert with x = xâ€² / 0.625 and y = (yâ€² âˆ’ 80) / 0.625. Match pixel-centre conventions in both implementations. Undo any verified flip only when returning to the physical sensor frame. Do not pad twice.

Compare VGA (640 Ã— 480), XGA (1024 Ã— 768) and, where stable, UXGA (1600 Ã— 1200) at a fixed camera pose. Scale factors to the active rectangle are 1, 0.625 and 0.4 respectively. One UXGA RGB565 frame costs 3,840,000 bytes. Keep the final square and exposure conditions comparable. Record visible edge markers, tiny-light recall, distortion and latency for each mode. A wide-angle lens can bend straight lines and reduce pixels per distant light. Calibrate intrinsics and distortion per sensor, lens and mode with multiple checkerboard poses. Test held-out reprojection error at the centre and edges. If rectifying, account for any field lost and apply the same mapping in training and inverse box projection.

Record the transform, RGB/BGR order, normalisation, target tensor layout and class list with the model. Compare a saved tensor and boxes from training and the phone on the same JPEG. Train and validate with the actual padding, JPEG artefacts, orientation and scale. Split by scene or journey to avoid near-duplicate leakage.

An eight-pixel lamp becomes about five pixels. Evaluate recall, false positives and colour confusion by source size and edge position. For a known physical height H and calibrated focal length fy, a simple frontal estimate is Z â‰ˆ fy H / h. Use h and fy in the same coordinate system. Scaling multiplies fy by 0.625 and moves the principal point vertically by the padding offset after scaling. A one-pixel error on five pixels is already 20% of the measured height. Check known distances, account for pose and distortion, and withhold unreliable estimates. Agree on error limits before trials.

## 4. Replace the delay with a measured cadence

In [aa4e0d0](https://github.com/aminekhettat/Cyclope-Project/commit/aa4e0d0), HTTP waited 33 ms after sending. [a75773a](https://github.com/aminekhettat/Cyclope-Project/commit/a75773a) changed that to 200 ms and used 200 ms in the active secure stream. Its 100 ms / 10 fps prototype was commented out. [47dcbc2](https://github.com/aminekhettat/Cyclope-Project/commit/47dcbc2) enabled the cropped path with 200 ms. The delay predates active cropping. No controlled measurement found explains the choice. CPU load, bandwidth and pacing remain hypotheses.

At the reviewed revision, 224 and 472 wait 100 ms on capture failure. Lines 242â€“243 are comments. Lines 244 and 526 wait 200 ms after successful sends. Line 488 waits 200 ms on conversion failure. Lines 410 and 450 belong to the disabled handler. Line 557 polls Wi-Fi every 500 ms. A 200 ms sleep plus 80 ms of work would yield about 3.57 fps, an illustration only.

Use a validated integer setting from 1 through 10. Start with a configuration value, then add authenticated runtime control if needed. Reject invalid values while retaining the last valid setting. Use a monotonic 64-bit clock such as esp_timer_get_time and test with a fake clock.

```text
deadline = now_us()
for each scheduled frame:
    wait until deadline without busy spinning
    period = round(1_000_000 / current_fps)
    process and send at most one fresh frame
    deadline += period
    while deadline < now_us():
        count a missed slot
        deadline += period
```

Reset the deadline on a rate change. Keep at most one newest ready frame. Bound slow writes and report missed slots instead of growing a stale queue. Periods at 1, 5 and 10 fps are 1000, 200 and 100 ms. Measure average payload rate as 8 Ã— mean JPEG bytes Ã— delivered fps. For example 50,000 bytes at 10 fps requires 4 Mbit/s before multipart, TLS, TCP and Wi-Fi overhead. Reuse a secure connection.

## 5. Close the cleartext path and handle failure

1. At lines 41â€“55, 96â€“99, 173â€“249 and 570â€“582 remove the plain WebServer, handlers, route registration, startup and polling. Keep the separate HTTPS task and let the Arduino loop yield. No redirect, fallback or unsecured diagnostic image. Inventory all clients before migration. A still can be decoded from one complete secure MJPEG part. If a secure snapshot route is needed later, reuse the same square encoder.
2. At 112â€“171 and 561â€“564 use HTTPD_SSL_TRANSPORT_SECURE, check startup and both route registrations, stop only a successfully started server on partial failure, and propagate failure to setup. Test that failed TLS leaves no cleartext listener. Bound Wi-Fi startup time, recover on disconnect and report actual state.
3. At 457â€“529 a synchronous endless handler can monopolise the server. Repeated capture failures can prevent detection of a departed client. Limit retries, close stalled sessions, release buffers on each path and isolate capture ownership from slow clients. Test a second request, abrupt disconnect, exhausted memory, malformed JPEG and recovery. Remove wildcard cross-origin access unless a specific trusted browser origin is required. Authenticate clients separately.
4. Wi-Fi credentials and a TLS private key are tracked. Treat them as exposed, coordinate rotation and provision per-device secrets outside Git. Keep real secrets out of pull requests, test fixtures, logs and downloadable firmware. Use disposable test credentials in isolated builds. Replacing a file does not erase its history. Review access to past artifacts with the maintainer.
5. The inspected self-signed RSA-2048/SHA-256 certificate is valid from 10 December 2026 to 10 December 2027 UTC and has one IP subject alternative name. DHCP may change the address. Choose a stable verified identity and a trusted local CA or managed trust anchor with renewal. Validate chain, identity and dates on the phone. Reject unknown, expired and mismatched certificates. Never disable verification.

### Verify each TLS version separately

The [Espressif TLS configuration guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/protocols/mbedtls.html) describes library capability. In the reviewed 4.0.0 S3 archive, esp_https_server.h defaults to secure port 443 and ESP_TLS_VER_ANY. All five inspected sdkconfig.h variants enable CONFIG_MBEDTLS_SSL_PROTO_TLS1_2 and omit TLS1_3. The original ELF contains ssl_tls12_server.c. No TLS 1.3 server was identified. The package SHA-256 is `a7b8bc581b75af1f671d9327f682357da9d8c728374fd296c41fd2e55236d0be`.

- TLS 1.2 is compiled in. A successful handshake and client validation still require a board test.
- TLS 1.3 is unavailable in this profile. If required, select or rebuild a compatible SDK with server support and CONFIG_MBEDTLS_SSL_PROTO_TLS1_3 enabled, rebuild the linked libraries and repeat both tests. A sketch macro cannot retrofit the prebuilt stack.
- On an authorised isolated bench, use a trusted test CA and correct identity. For example run `openssl s_client -connect "$IP:443" -verify_ip "$IP" -CAfile test-ca.pem -verify_return_error -tls1_2`, then repeat with `-tls1_3`. Expect 1.2 to succeed with a matching trusted certificate and 1.3 to fail on the original profile. Record protocol, cipher, verification result and receipt of a complete valid JPEG separately. Repeat with the actual phone. Confirm TCP port 80 stays closed on boot, failed startup, reconnect and stream errors.

## 6. Read the original CI result critically

[Run 50044959358](https://github.com/aminekhettat/Cyclope-Project/actions/runs/50044959358) built firmware 0.1.0 at the reviewed SHA. Artifact 17111376719 had 14-day retention. Its SHA-256 was `477bf292c2400b350dac61c6384845073f9a25f80b8da20e6a628564a77f81a7`. The clean manifest matched the LF sketch SHA-256 `5fd2c3dfe7fd686d5603f0f6a5fd56443027835a253070fffe91b3f676f4fc25`. Preserve sanitised reports independently of expiring binaries.

- Arduino CLI 1.5.1, esp32:esp32 4.0.0, esp32s3, OPI PSRAM, 16 MB flash, two build jobs. Compilation and linking succeeded. Program 1,269,324 / 1,310,720 bytes (96% reported), leaving 41,396 bytes in the selected application partition. Globals 60,860 / 327,680 bytes (18%), leaving 266,820 before runtime allocations. Neither figure measures available PSRAM.
- Two compiler warnings: HTTP_ANY redefinition and a multiline comment at line 48. Remove the competing plain server header and trailing continuation in the comment. Rebuild with all warnings enabled. Verify the results before declaring them resolved.
- Version and compilation block CI. Cppcheck 2.19.0 returned 1 with six C-style casts (117, 120, 292, 315, 364, 508) and a pointer-to-const suggestion (252). The workflow allows that step to fail. Check the pointed-to API types, use explicit appropriate C++ conversions and make read-only input const where compatible. The profile analyses the sketch alone as C++17 unix32, omits SDK headers and suppresses missingIncludeSystem. It cannot establish full target correctness.
- No separate lint gate, MISRA admission, firmware unit tests, integration tests, UBSan run or board test. Production function, line and branch coverage are each **unmeasured**. No coverage exclusions or blocking thresholds are defined. The Python YOLO timing script does not exercise this firmware.
- A separate local build attempt stopped before compiling because the installed core was 3.1.0 with CLI 1.1.1. Storage headroom prevented installing the full pinned toolchain. A separate local HTTPS edit received seven style findings from Cppcheck 2.13.0 and thirteen misra-config errors. These configuration errors leave admission unresolved. Those results do not replace the original CI evidence.

## 7. Build the quality pipeline in small steps

Viet-An, make each stage fail deliberately in a disposable test branch, then remove the fixture and show that the corrected stage passes. Keep the target build available even when static analysis blocks executable tests. The following is a plan for later implementation.

### Check flash capacity and application slots separately

Viet-An, these are reproducible build settings. Your IDE and physical board may differ.

1. In Arduino IDE open **Tools â†’ Board â†’ Boards Manager**, select **esp32 by Espressif Systems** version **4.0.0**, then **Tools â†’ Board â†’ esp32 â†’ ESP32S3 Dev Module**. Check **Tools â†’ PSRAM â†’ OPI PSRAM** and **Tools â†’ Flash Size â†’ 16MB (128Mb)** against the module specification. On an authorised bench record detected flash size, psramFound() and ESP.getPsramSize(). Stop if they disagree. Flash stores the program and data. PSRAM holds working buffers.
2. Open **Tools â†’ Partition Scheme** and record the actual choice. The [4.0.0 board definitions](https://github.com/espressif/arduino-esp32/blob/4.0.0/boards.txt) list the menu options. The reviewed toolchain specifies FlashSize=16M without PartitionScheme. There is no sketch partition CSV. Increasing Flash Size alone does not enlarge the application slot.
3. The partition binary examined from run 50044959358 matches [default.csv](https://github.com/espressif/arduino-esp32/blob/4.0.0/tools/partitions/default.csv). OTA slots start at 0x10000 and 0x150000, each 0x140000 bytes. SPIFFS begins at 0x290000. The core dump starts at 0x3F0000 and ends at 0x400000 exclusive. This layout uses 4 MiB, leaving 12 MiB unassigned **if** the device has 16 MiB. The program occupies 1,269,324 / 1,310,720 = **96.84%** of one slot.
4. For a build-only comparison select **Tools â†’ Partition Scheme â†’ 16M Flash (3MB APP/9.9MB FATFS)**. [app3M_fat9M_16MB.csv](https://github.com/espressif/arduino-esp32/blob/4.0.0/tools/partitions/app3M_fat9M_16MB.csv) gives two 0x300000-byte slots at 0x10000 and 0x310000. The same program would occupy **40.35%** of one 3,145,728-byte slot. Rebuild to obtain the real numerator. A larger slot does not accelerate the codec.
5. In a future CI comparison use Arduino CLI 1.5.1 and the pinned core. Run the wrapperâ€™s version and install steps. In two disposable copies set only the fqbn field in toolchain.json to the respective value below, then run `python3 scripts/quality.py compile` in each. Keep separate caches, manifests and output directories. Confirm the full FQBN in version.json. Use **Verify** in the IDE, without uploading.

```text
esp32:esp32:esp32s3:PSRAM=opi,FlashSize=16M
esp32:esp32:esp32s3:PSRAM=opi,FlashSize=16M,PartitionScheme=app3M_fat9M_16MB
```

Locate each generated *.partitions.bin and use the matching Espressif [partition table utility](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/partition-tables.html), for example `python "$IDF_PATH/components/partition_table/gen_esp32part.py" "$PARTITIONS_BIN" decoded.csv`. Compare labels, subtypes, offsets, sizes, non-overlap, end address and linker limit with the chosen CSV. Save the decoded table and hashes with the run. If the historical artifact has expired, label a reproduction separately.

**Before any future reflash**, inventory filesystem users, NVS, OTA state and device-specific data. The example changes SPIFFS to FATFS and moves partitions. An ordinary application OTA cannot safely migrate the table. On authorised equipment back up the original table, firmware and data privately, verify hashes and a restore on a spare device, plan filesystem export/import and rollback, then test both OTA slots and data persistence. Never format automatically on a mount failure. If 3 MiB is insufficient, evaluate a custom CSV with two aligned 4 MiB slots, for example 0x10000 and 0x410000, data starting no earlier than 0x810000. Reserve metadata and core dump space, update the board size limits and validate the generated binary before any deployment.

### Compare executable size and speed without guessing savings

The original runâ€™s ELF gave the following indicative function-symbol sums in bytes. Each row groups names by a pattern and counts a function address once within that row.

| Name pattern | Bytes |
|---|---:|
| mbedtls_ | 89,088 |
| jpeg | 65,421 |
| wifi | 34,652 |
| wpa_ | 22,642 |
| tcp_ | 18,422 |
| WebServer | 13,349 |
| httpd_ | 11,169 |
| cropAndEncode | 385 |

Use the bundled Xtensa tools on the unstripped ELF, for example `xtensa-esp32s3-elf-nm -S --size-sort --defined-only -C "$ELF"`. Record tool version and name matching rules. Filter defined text functions, match demangled names, group aliases by address and count one size per address per pattern. Check weak symbols separately. Publish only sanitised aggregates. Different matching, inlining or link-time optimisation can change the totals. Groups can overlap and omit constants, data, padding, unnamed code and callees. Do not add the rows or claim the WebServer figure as saved flash. HTTPS still needs httpd_. The 385-byte wrapper says little about JPEG processing time.

For a controlled comparison build the baseline and one change at a time with the same partition, core, flags and clean build directories. Compare ELF sections with the target size tool, linker map object contributions, final application binary, static RAM and runtime peaks. Preserve the map privately and share sanitised totals. Verify that HTTPS and failure tests still pass.

[platform.txt for 4.0.0](https://github.com/espressif/arduino-esp32/blob/4.0.0/platform.txt) defaults to -Os for release. Keep it as the reference. In separate build-only trials add `--build-property compiler.optimization_flags=-O2` or `--build-property compiler.optimization_flags=-O3` to the equivalent Arduino CLI compile command while retaining all existing options. Check verbose compiler commands for the effective final flag and rebuild from clean caches. Prebuilt JPEG, Wi-Fi and TLS libraries do not change with sketch flags. Compare output correctness, flash, stack, CPU cycles, p95 frame time, power and sustained delivery on the same board. Keep the smallest variant that meets quality and timing targets. A higher optimisation level does not guarantee SIMD.

### Step A. Reproduce the target build

From 02-Embedded/01-Software/ESP32Cam_Cyclope_III with the pinned CLI in an isolated environment:

```sh
python3 scripts/quality.py version
python3 scripts/quality.py install
python3 scripts/quality.py compile
python3 scripts/quality.py cppcheck
```

Preserve the version header check, compile and link the actual sketch, fail on compiler errors or warnings and on missing ELF or manifest. With tee enable pipefail. Archive the board options, source SHA, dependency versions, linker map totals and warnings summary. Recheck partition headroom before adding libraries.

### Step B. Put static checks before execution

Use separate GitHub Actions jobs for target-build and static. Run formatting checks, clang-tidy with a real compilation database and Cppcheck with the Arduino-generated translation unit, target defines and includes. Pin tool versions and lint Python tooling separately. Remove continue-on-error for required checks. Keep diagnostics visible. Use an applicable MISRA C++ review for C++ and the appropriate C rules for C units. The Cppcheck MISRA C add-on alone cannot certify this sketch. Document edition, covered rules, manual review and approved advisory deviations. Block executable jobs on Mandatory or Required findings, unknown classifications, tool errors, missing evidence or stale reports.

Suggested dependency graph in workflow pseudocode:

```text
target-build and static run independently
host-unit, host-ubsan and coverage need successful static
integration needs target-build, host-unit, host-ubsan and coverage
authorised board tests need integration and protected runner approval
publish sanitised reports even on failure
required summary fails for missing, skipped or failed mandatory checks
```

Use a pull_request trigger targeting the firmware branch and paths covering source, tests, build configuration and workflow. The reviewed filters exclude this documentation path. Run release validation on the exact candidate SHA. Avoid untrusted code on a privileged hardware runner.

### Step C. Exercise production logic on the host

Extract small C++ units for geometry, frame validation, buffer ownership and cadence. Inject a clock, camera and sender at the boundaries. Link the same production sources into Unity or an equivalent native test runner. Test doubles provide inputs and record calls. Do not copy the algorithm into tests.

| Test input | Expected result |
|---|---|
| XGA corner markers and colour bars | All four corners retained, 80 rows per band, no swapped channels |
| Uniform image, one-pixel light, strip boundary | Uniform value retained, reference error within pre-agreed tolerance, no seams |
| Invalid length, wrong dimensions, allocation failure | No frame published, each acquired buffer released once |
| Rates 0, 1, 5, 10, 11 and an overrun | Reject 0 and 11, correct deadlines, count misses without bursts |
| Failed TLS startup or partial write | No cleartext route, no truncated frame treated as complete |

Compile **and link** the real host production objects with `-g -fsanitize=undefined -fno-sanitize-recover=all` using compatible GCC or Clang. Run the tests and fail on any diagnostic, abnormal exit, missing suite or zero tests. Verify failure propagation using an isolated intentional fault fixture. Document pointer width, target-only assembly, hardware and SDK differences. Keep the actual S3 build mandatory.

### Step D. Measure three independent coverage gates

Build a separate instrumented host variant with GCC --coverage at compile and link. Clear only its own old counters. Run the admitted test suite, then use a pinned gcovr version supporting all three thresholds. Example from a future firmware root with extracted production sources in src:

```sh
gcovr --root . --filter 'src/' --print-summary \
  --fail-under-function 90 --fail-under-line 90 --fail-under-branch 90 \
  --json-summary test-reports/coverage.json --html-details test-reports/coverage.html
```

Create the report directory first. Check that the selected version supports these flags. Compare the included files to a production manifest. Include remaining sketch logic via mapped generated sources or report it explicitly as unmeasured and block a whole-firmware claim. The sample filter alone would miss today's sketch. Exclude only documented test doubles, test code, third-party SDK and generated glue. Never exclude error branches to reach the threshold. Fail on missing files, empty denominators or **any** metric below 90%. Publish covered/total functions, executable lines and branch outcomes separately, with missed locations.

### Step E. Integrate and measure on a dedicated board

Send known JPEG fixtures through the real codec, multipart framing and a validating client. Check every declared length, decoded size and boundary. Inject broken frames and slow or disconnected readers. Confirm recovery without stale replay. Keep host results separate from the board run.

For each candidate, use the same mounted chart, lighting, focus, network conditions and phone. Include edge lights, small distant lights, motion and low light. Warm up first. At 1, 5 and 10 fps run five minutes each, giving 300, 1,500 and 3,000 scheduled frames respectively. Repeat and document variability. Check the intermediate settings too.

- Record capture, decode, filter, pad, encode, TLS write, phone reception and inference times. Use a monotonic timer per device and synchronise clocks before comparing timestamps across devices. Report median, p95, p99, delivered fps, missed slots, corrupt frames, frame age, bytes, CPU use and memory minima.
- Require zero wrong-size images, zero raw fallback, zero cleartext listeners, no leaks or resets and correct coordinate round trips within one source pixel for continuous geometry. Agree on acceptable delivery jitter, recall by size, colour confusion and distance error before running. Report a missed rate as a failure to meet that setting. Do not claim 10 fps from a delay constant.
- Write a screen-reader-friendly test-reports/summary.md with headings, textual pass/fail, SHA, board, tools, commands, thresholds, observed values, limitations and the next action. Link JUnit, coverage, static findings and sanitised timing data. Avoid colour-only status and private data. A skipped board job means hardware remains unverified.

**First milestone:** show one edge-labelled XGA fixture, its filtered padded square and the inverse mapping test. Then demonstrate secure-only delivery, measured scheduling and the three coverage reports before requesting release approval.
