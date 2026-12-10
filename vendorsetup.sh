#!/bin/bash
# Izumi prepares assets explicitly. Sourcing envsetup never downloads software.
for izumi_microg_component in GmsCore GsfProxy FakeStore; do
    if [ ! -f "vendor/partner_gms/$izumi_microg_component/$izumi_microg_component.apk" ]; then
        echo "Izumi: prepare microG with python3 vendor/partner_gms/tools/fetch_apks.py --android-root ."
        break
    fi
done
unset izumi_microg_component
