#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)

from extract_utils.fixups_lib import (
    lib_fixup_remove,
    lib_fixups,
    lib_fixups_user_type,
)

from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    "device/motorola/sm6450-common",
    "hardware/motorola",
    "hardware/qcom-caf/sm8450-6.6",
    "hardware/qcom-caf/wlan",
    "vendor/qcom/opensource/commonsys/display",
    "vendor/qcom/opensource/commonsys-intf/display",
    "vendor/qcom/opensource/dataservices",
]

libs_add_vendor_suffix = (
    "com.qualcomm.qti.dpm.api@1.0",
    "com.qualcomm.qti.imscmservice@2.0",
    "com.qualcomm.qti.imscmservice@2.1",
    "com.qualcomm.qti.imscmservice@2.2",
    "com.qualcomm.qti.uceservice@2.0",
    "com.qualcomm.qti.uceservice@2.1",
    "com.qualcomm.qti.uceservice@2.2",
    "com.qualcomm.qti.uceservice@2.3",
    "vendor.qti.ImsRtpService-V1-ndk",
    "vendor.qti.diaghal-V1-ndk",
    "vendor.qti.hardware.dpmaidlservice-V1-ndk",
    "vendor.qti.hardware.fm-V1-ndk",
    "vendor.qti.hardware.fm@1.0",
    "vendor.qti.hardware.radio.ims@1.0",
    "vendor.qti.hardware.radio.ims@1.1",
    "vendor.qti.hardware.radio.ims@1.2",
    "vendor.qti.hardware.radio.ims@1.3",
    "vendor.qti.hardware.radio.ims@1.4",
    "vendor.qti.hardware.radio.ims@1.5",
    "vendor.qti.hardware.radio.ims@1.6",
    "vendor.qti.hardware.radio.ims@1.7",
    "vendor.qti.hardware.radio.ims@1.8",
    "vendor.qti.ims.callcapability@1.0",
    "vendor.qti.ims.callcapabilityaidlservice-V1-ndk",
    "vendor.qti.ims.callinfo@1.0",
    "vendor.qti.ims.configaidlservice-V1-ndk",
    "vendor.qti.ims.connectionaidlservice-V1-ndk",
    "vendor.qti.ims.factoryaidlservice-V1-ndk",
    "vendor.qti.ims.imscmaidlservice-V1-ndk",
    "vendor.qti.ims.rcsconfig@1.0",
    "vendor.qti.ims.rcsconfig@1.1",
    "vendor.qti.ims.rcsconfig@2.0",
    "vendor.qti.ims.rcsconfig@2.1",
    "vendor.qti.ims.rcssipaidlservice-V1-ndk",
    "vendor.qti.ims.rcsuceaidlservice-V1-ndk",
    "vendor.qti.ims.uceaidlservice-V1-ndk",
    "vendor.qti.qccsyshal_aidl-V1-ndk",
    "vendor.qti.qccvndhal_aidl-V1-ndk",
)


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    if partition != "vendor":
        return None

    return f"{lib}_{partition}"


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    libs_add_vendor_suffix: lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
    'system_ext/etc/permissions/moto-telephony.xml': blob_fixup().regex_replace(
        '/system/', '/system_ext/'
    ),
    'system_ext/priv-app/ims/ims.apk': blob_fixup()
        .apktool_patch('ims-patches'),
    'vendor/etc/izat.conf': blob_fixup()
        .regex_replace(
            r'(PROCESS_NAME=slim_daemon\nPROCESS_ARGUMENT=\nPROCESS_STATE=)ENABLED',
            r'\1DISABLED',
        ),
    'vendor/etc/seccomp_policy/qcrilnr@2.0.policy': blob_fixup()
        .add_line_if_missing('execveat: 1'),
    'vendor/etc/sensors/hals.conf': blob_fixup()
        .add_line_if_missing('sensors.moto_ext.so'),
    (
        'vendor/lib64/hw/libaudioeffecthal.qti.so',
        'vendor/lib64/libdpps.so',
        'vendor/lib64/libsnapdragoncolor-manager.so',
    ): blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v36.so'),
    'vendor/lib64/libqcodec2_core.so': blob_fixup()
        .add_needed('libcodec2_shim.so')
        .replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
    (
        'vendor/bin/qguard',
        'vendor/lib64/libqcodec2_utils.so',
        'vendor/lib64/liboemcrypto.so',
        'vendor/lib64/libops.so',
    ): blob_fixup()
        .replace_needed('vendor.qti.hardware.display.config-V5-ndk.so', 'vendor.qti.hardware.display.config-V12-ndk.so')
        .replace_needed('vendor.qti.hardware.display.config-V7-ndk.so', 'vendor.qti.hardware.display.config-V12-ndk.so'),
    'vendor/lib64/libsensorndkbridge.so': blob_fixup()
        .replace_needed('android.hardware.sensors-V2-ndk.so', 'android.hardware.sensors-V3-ndk.so'),
    (
       'vendor/etc/media_codecs_parrot_v0.xml',
    ): blob_fixup()
        .regex_replace('.+media_codecs_(google_audio|google_c2|google_telephony|vendor_audio|dolby_audio).+\n', ''),
    'vendor/lib64/libaudioserviceexampleimpl.so': blob_fixup()
        .add_needed('libaudioutils_shim.so')
        .add_needed('libbluetooth_audio_session_aidl_shim.so')
        .binary_regex_replace(
            b'BluetoothAudioSession14GetAudioConfigEv', 
            b'BluetoothAudioSession14GetAudioConfV4Ev',
        ),
    'vendor/lib64/libperfgluelayer.so': blob_fixup()
        .sig_replace('87 08 00 94', '1F 20 03 D5'),
}  # fmt: skip

module = ExtractUtilsModule(
    "sm6450-common",
    "motorola",
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

module.add_proprietary_file("proprietary-files-fm.txt").add_copy_files_guard(
    "TARGET_HAS_FM", "true"
)

if __name__ == "__main__":
    utils = ExtractUtils.device(module)
    utils.run()
