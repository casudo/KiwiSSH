# Supported OS/Device Types

| Vendor                   | OS/Device Type                                                                                                                              | YAML file                                                                                  | Notes                                                                    |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| Generic                  | Cisco-like CLI                                                                                                                              | [generic_cisco.yaml](/backend/config/vendors/generic_cisco.yaml)                                       | Minimal `show running-config` model for Cisco-like CLIs without own model |
| 6WIND                    | VSR                                                                                                                                         | [6wind_vsr.yaml](/backend/config/vendors/6wind_vsr.yaml)                                   |                                                                          |
| A10 Networks             | A10 ACOS                                                                                                                                    | [a10_acos.yaml](/backend/config/vendors/a10_acos.yaml)                                     |                                                                          |
| Accedian Networks        | AEN                                                                                                                                         | [accedian_aen.yaml](/backend/config/vendors/accedian_aen.yaml)                             | Accedian Performance Elements (NIDs)                                     |
| Acme Packet              | Acme Packet                                                                                                                                 | [acmepacket_acmepacket.yaml](/backend/config/vendors/acmepacket_acmepacket.yaml)           |                                                                          |
| AddPack                  | AddPack                                                                                                                                     | [addpack_addpack.yaml](/backend/config/vendors/addpack_addpack.yaml)                       |                                                                          |
| Adtran                   | Total Access (AOS)                                                                                                                          | [adtran_aos.yaml](/backend/config/vendors/adtran_aos.yaml)                                 |                                                                          |
| Adtran                   | ADVA                                                                                                                                        | [adtran_adva.yaml](/backend/config/vendors/adtran_adva.yaml)                               | [ADVA](#adtran-adva)                                                     |
| Alcatel-Lucent           | AOS                                                                                                                                         | [alcatel_aos.yaml](/backend/config/vendors/alcatel_aos.yaml)                               | AOS6 - vxworks-based                                                     |
| Alcatel-Lucent           | AOS7                                                                                                                                        | [alcatel_aos7.yaml](/backend/config/vendors/alcatel_aos7.yaml)                             | AOS7 and AOS8 - Linux-based                                              |
| Alcatel-Lucent           | ISAM                                                                                                                                        | [alcatel_isam.yaml](/backend/config/vendors/alcatel_isam.yaml)                             |                                                                          |
| Alcatel-Lucent           | SROS                                                                                                                                        | [alcatel_sros.yaml](/backend/config/vendors/alcatel_sros.yaml)                             | Formerly TiMOS                                                           |
| Alcatel-Lucent           | Wireless                                                                                                                                    | [aruba_aosw.yaml](/backend/config/vendors/aruba_aosw.yaml)                                 | Same model as Arube Wireless (AOS-W)                                     |
| Allied Telesis           | Alliedware Plus                                                                                                                             | [alliedtelesis_awplus.yaml](/backend/config/vendors/alliedtelesis_awplus.yaml)             |                                                                          |
| Allied Telesis           | PowerConnect                                                                                                                                | [alliedtelesis_powerconnect.yaml](/backend/config/vendors/alliedtelesis_powerconnect.yaml) | AT-8000S, AT-8000GS series                                               |
| Arbor Networks           | ArbOS                                                                                                                                       | [arbornetworks_arbos.yaml](/backend/config/vendors/arbornetworks_arbos.yaml)               |                                                                          |
| Arista                   | EOS                                                                                                                                         | [arista_eos.yaml](/backend/config/vendors/arista_eos.yaml)                                 |                                                                          |
| Arris | C4CMTS | [arris_c4cmts](/backend/config/vendors/arris_c4cmts.yaml) | |
| Aruba                    | AOS-CX                                                                                                                                      | [aruba_aoscx.yaml](/backend/config/vendors/aruba_aoscx.yaml)                               | [AOS-CX](#hpe-aruba-networking)                                          |
| Aruba                    | AOS-W                                                                                                                                       | [aruba_aosw.yaml](/backend/config/vendors/aruba_aosw.yaml)                                 | [AOS-W](#hpe-aruba-networking)                                           |
| Aruba                    | IAP/Instant                                                                                                                                 | [aruba_iap.yaml](/backend/config/vendors/aruba_iap.yaml)                                   | [Aruba Instant](#hpe-aruba-networking)                                   |
| Asterfusion              | AsterNOS                                                                                                                                    | [asterfusion_asternos.yaml](/backend/config/vendors/asterfusion_asternos.yaml)             |                                                                          |
| AudioCodes               | AudioCodes                                                                                                                                  | [audiocodes_audiocodes.yaml](/backend/config/vendors/audiocodes_audiocodes.yaml)           | AudioCodes Mediant devices version > 7.0                                 |
| AudioCodes               | MediaPack                                                                                                                                   | [audiocodes_mediapack.yaml](/backend/config/vendors/audiocodes_mediapack.yaml)             | MediaPack MP1xx and Mediant 1000 devices (firmware v4.xx, v5.xx, v6.xx)  |
| Avaya | VOSS | [avaya_voss](/backend/config/vendors/avaya_voss.yaml) | VSP Operating System Software |
| Avaya | BOSS | [avaya_boss](/backend/config/vendors/avaya_boss.yaml) | Baystack Operating System Software |
| BDCOM                    | BDCOM                                                                                                                                       | [bdcom_bdcom.yaml](/backend/config/vendors/bdcom_bdcom.yaml)                               | BDCOM S2200PB, S2200-B, S2500-B, S2500-C, S2500PB, S2500-P, S2900 series |
| Brocade                  | FabricOS                                                                                                                                    | [brocade_fabricos.yaml](/backend/config/vendors/brocade_fabricos.yaml)                     |                                                                          |
| Brocade                  | Enhanced FabricOS                                                                                                                           | [brocade_efos.yaml](/backend/config/vendors/brocade_efos.yaml)                             |                                                                          |
| Brocade                  | FastIron                                                                                                                                    | [brocade_fastiron.yaml](/backend/config/vendors/brocade_fastiron.yaml)                     |                                                                          |
| Brocade                  | IronWare                                                                                                                                    | [brocade_ironware.yaml](/backend/config/vendors/brocade_ironware.yaml)                     |                                                                          |
| Brocade                  | NOS (Network Operating System)                                                                                                              | [brocade_nos.yaml](/backend/config/vendors/brocade_nos.yaml)                               |                                                                          |
| Brocade                  | 6910                                                                                                                                        | [brocade_6910.yaml](/backend/config/vendors/brocade_6910.yaml)                             |                                                                          |
| Brocade                  | SLX-OS                                                                                                                                      | [brocade_slxos.yaml](/backend/config/vendors/brocade_slxos.yaml)                           |                                                                          |
| Brocade                  | Vyatta                                                                                                                                      | [brocade_vyatta.yaml](/backend/config/vendors/brocade_vyatta.yaml)                         | Also used for Vyos <= 1.2.x, for newer versions use the VyOS model       |
| Calix                    | AXOS                                                                                                                                        | [calix_axos.yaml](/backend/config/vendors/calix_axos.yaml)                                 |                                                                          |
| Cambium                  | Cambium ePMP                                                                                                                                | [cambium_epmp.yaml](/backend/config/vendors/cambium_epmp.yaml)                             | ePMP series                                                              |
| Cambium                  | PMP 450 series                                                                                                                              | [cambium_pmp450.yaml](/backend/config/vendors/cambium_pmp450.yaml)                         | |
| Casa                     | Casa                                                                                                                                        | [casa_casa.yaml](/backend/config/vendors/casa_casa.yaml)                                   |                                                                          |
| Centec Networks          | CNOS                                                                                                                                        | [centec_cnos.yaml](/backend/config/vendors/centec_cnos.yaml)                               |                                                                          |
| Check Point              | GaiaOS                                                                                                                                      | [checkpoint_gaiaos.yaml](/backend/config/vendors/checkpoint_gaiaos.yaml)                   |                                                                          |
| Ciena                    | SAOS                                                                                                                                        | [ciena_saos.yaml](/backend/config/vendors/ciena_saos.yaml)                                 | Used for 6.x                                                             |
| Ciena                    | SAOS 10                                                                                                                                     | [ciena_saos10.yaml](/backend/config/vendors/ciena_saos10.yaml)                             | Used for 10.x                                                            |
| Cisco                    | ACS                                                                                                                                         | [cisco_acs.yaml](/backend/config/vendors/cisco_acs.yaml)                                   |                                                                          |
| Cisco                    | AireOS                                                                                                                                      | [cisco_aireos.yaml](/backend/config/vendors/cisco_aireos.yaml)                             | [AireOS](#cisco-aireos)                                                  |
| Cisco                    | IOS                                                                                                                                         | [cisco_ios.yaml](/backend/config/vendors/cisco_ios.yaml)                                   |                                                                          |
| Cisco                    | IOS-XR                                                                                                                                      | [cisco_iosxr.yaml](/backend/config/vendors/cisco_iosxr.yaml)                               |                                                                          |
| Cisco                    | NXOS                                                                                                                                        | [cisco_nxos.yaml](/backend/config/vendors/cisco_nxos.yaml)                                 |                                                                          |
| Cisco                    | ASA                                                                                                                                         | [cisco_asa.yaml](/backend/config/vendors/cisco_asa.yaml)                                   |                                                                          |
| Cisco                    | AsyncOS                                                                                                                                     | [cisco_asyncos.yaml](/backend/config/vendors/cisco_asyncos.yaml)                           |                                                                          |
| Cisco                    | CatOS                                                                                                                                       | [cisco_catos.yaml](/backend/config/vendors/cisco_catos.yaml)                               |                                                                          |
| Cisco                    | Catalyst Express                                                                                                                            | [cisco_ce.yaml](/backend/config/vendors/cisco_ce.yaml)                                     | |
| Cisco                    | ExaLink Fusion (Nexus 3550-F)                                                                                                               | [cisco_exalink.yaml](/backend/config/vendors/cisco_exalink.yaml)                           | [Cisco ExaLink](#cisco-nexus-3550-f-exalink-fusion)                      |
| Cisco                    | NGA                                                                                                                                         | [cisco_nga.yaml](/backend/config/vendors/cisco_nga.yaml)                                   |                                                                          |
| Cisco                    | SMA                                                                                                                                         | [cisco_sma.yaml](/backend/config/vendors/cisco_sma.yaml)                                   |                                                                          |
| Cisco                    | SMB (Nikola series)                                                                                                                         | [cisco_smb.yaml](/backend/config/vendors/cisco_smb.yaml)                                   |                                                                          |
| Cisco | FireLinuxOS | [cisco_firelinuxos.yaml](/backend/config/vendors/cisco_firelinuxos.yaml) | |
| Cisco                    | UCS                                                                                                                                         | [cisco_ucs.yaml](/backend/config/vendors/cisco_ucs.yaml)                                   |                                                                          |
| Cisco                    | Viptela                                                                                                                                     | [cisco_viptela.yaml](/backend/config/vendors/cisco_viptela.yaml)                           |                                                                          |
| Citrix                   | NetScaler                                                                                                                                   | [citrix_netscaler.yaml](/backend/config/vendors/citrix_netscaler.yaml)                     |                                                                          |
| Coriant (former Tellabs) | TMOS (8800)                                                                                                                                 | [coriant_tmos.yaml](/backend/config/vendors/coriant_tmos.yaml)                             |                                                                          |
| Coriant (former Tellabs) | 8600                                                                                                                                        | [coriant_8600.yaml](/backend/config/vendors/coriant_8600.yaml)                             |                                                                          |
| Coriant (former Tellabs) | Groove                                                                                                                                      | [coriant_groove.yaml](/backend/config/vendors/coriant_groove.yaml)                         |                                                                          |
| ComNet                   | Microsemi Switch                                                                                                                            | [comnet_ms.yaml](/backend/config/vendors/comnet_ms.yaml)                                   |                                                                          |
| Comtrol                  | RocketLinx                                                                                                                                  | [comtrol_rocketlinx.yaml](/backend/config/vendors/comtrol_rocketlinx.yaml)                 |                                                                          |
| Cumulus                  | Linux                                                                                                                                       | [cumulus_linux.yaml](/backend/config/vendors/cumulus_linux.yaml)                           | [Cumulus Linux](#cumulus-linux)                                          |
| Datacom                  | Datacom                                                                                                                                     | [datacom_datacom.yaml](/backend/config/vendors/datacom_datacom.yaml)                       | For DmSwitch 3000                                                        |
| DCN                      | DCN                                                                                                                                         | [cisco_ios.yaml](/backend/config/vendors/cisco_ios.yaml)                                   | Same model as Cisco IOS                                                  |
| DELL                     | PowerConnect                                                                                                                                | [dell_powerconnect.yaml](/backend/config/vendors/dell_powerconnect.yaml)                   |                                                                          |
| DELL                     | AOSW                                                                                                                                        | [aruba_aosw.yaml](/backend/config/vendors/aruba_aosw.yaml)                                 | Same model as Aruba Wireless (AOSW)                                      |
| DELL                     | Dell X-Series                                                                                                                               | [dell_dellx.yaml](/backend/config/vendors/dell_dellx.yaml)                                 |                                                                          |
| DELL                     | EMC Networking OS6                                                                                                                          | [dell_os6.yaml](/backend/config/vendors/dell_os6.yaml)                                     |                                                                          |
| DELL                     | EMC Networking OS10                                                                                                                         | [dell_os10.yaml](/backend/config/vendors/dell_os10.yaml)                                   | [Dell EMC Networking OS10](#dell-emc-networking-os10)                    |
| D-Link                   | D-Link                                                                                                                                      | [dlink_dlink.yaml](/backend/config/vendors/dlink_dlink.yaml)                               |                                                                          |
| D-Link                   | D-Link NextGen                                                                                                                              | [dlink_dlinknextgen.yaml](/backend/config/vendors/dlink_dlinknextgen.yaml)                 | Cisco-like CLI                                                           |
| ECI Telecom              | ECIapollo                                                                                                                                   | [ecitelecom_eciapollo.yaml](/backend/config/vendors/ecitelecom_eciapollo.yaml)             |                                                                          |
| EdgeCore                 | ECS3510, ES3526XA-V2, ES3528M                                                                                                               | [edgecore_edgecos.yaml](/backend/config/vendors/edgecore_edgecos.yaml)                     |                                                                          |
| Eltex                    | Eltex                                                                                                                                       | [eltex_eltex.yaml](/backend/config/vendors/eltex_eltex.yaml)                               |                                                                          |
| Ericsson/Redback         | IPOS                                                                                                                                        | [ericssonredback_ipos.yaml](/backend/config/vendors/ericssonredback_ipos.yaml)             | Formerly SEOS                                                            |
| Ericsson/Redback         | Minilink 6600                                                                                                                               | [ericssonredback_ml6600.yaml](/backend/config/vendors/ericssonredback_ml6600.yaml)         |                                                                          |
| Extreme Networks         | WM                                                                                                                                          | [motorola_rfs.yaml](/backend/config/vendors/motorola_rfs.yaml)                             | Uses Motorola's RFS vendor file                                          |
| Extreme Networks         | EXOS                                                                                                                                        | [extreme_exos.yaml](/backend/config/vendors/extreme_exos.yaml)                             |                                                                          |
| Extreme Networks         | VOSS                                                                                                                                        | [extreme_voss.yaml](/backend/config/vendors/extreme_voss.yaml)                             |                                                                          |
| Extreme Networks         | Enterasys B/C-Series                                                                                                                        | [extreme_enterasys.yaml](/backend/config/vendors/extreme_enterasys.yaml)                   |                                                                          |
| Extreme Networks         | Enterasys 800-Series                                                                                                                        | [extreme_enterasys800.yaml](/backend/config/vendors/extreme_enterasys800.yaml)             |                                                                          |
| F5                       | F5OS                                                                                                                                        | [f5_f5os.yaml](/backend/config/vendors/f5_f5os.yaml)                                       |                                                                          |
| F5                       | TMOS                                                                                                                                        | [f5_tmos.yaml](/backend/config/vendors/f5_tmos.yaml)                                       |                                                                          |
| Fiberstore (fs.com)      | S3400                                                                                                                                       | [fiberstore_fsos.yaml](/backend/config/vendors/fiberstore_fsos.yaml)                       |                                                                          |
| Fiberstore (fs.com)      | S3800                                                                                                                                       | [gcom_bnps.yaml](/backend/config/vendors/gcom_bnps.yaml)                                   | Same model as GCOM BNPS                                                  |
| Fiberstore (fs.com)      | S3900                                                                                                                                       | [edgecore_edgecos.yaml](/backend/config/vendors/edgecore_edgecos.yaml)                     | Same model as Edgecore EdgeCOS                                           |
| Fiberstore (fs.com)      | S3900-R                                                                                                                                     | [bdcom_bdcom.yaml](/backend/config/vendors/bdcom_bdcom.yaml)                               | Same model as BDCOM                                                      |
| Fiberstore (fs.com)      | S5800, S5850                                                                                                                                | [centec_cnos.yaml](/backend/config/vendors/centec_cnos.yaml)                               | Same model as Centec CNOS                                                |
| Firebrick                | Firebrick                                                                                                                                   | [firebrick_firebrick.yaml](/backend/config/vendors/firebrick_firebrick.yaml)               |                                                                          |
| Force10                  | DNOS                                                                                                                                        | [force10_dnos.yaml](/backend/config/vendors/force10_dnos.yaml)                             |                                                                          |
| Force10                  | FTOS                                                                                                                                        | [force10_ftos.yaml](/backend/config/vendors/force10_ftos.yaml)                             |                                                                          |
| Fortinet                 | FortiGate                                                                                                                                   | [fortinet_fortigate.yaml](/backend/config/vendors/fortinet_fortigate.yaml)                 | [FortiGate](#fortinet-device-types)                                      |
| Fortinet                 | FortiOS                                                                                                                                     | [fortinet_fortios.yaml](/backend/config/vendors/fortinet_fortios.yaml)                     | [FortiOS](#fortinet-device-types)                                        |
| Fortinet                 | FortiWLC                                                                                                                                    | [fortinet_wlc.yaml](/backend/config/vendors/fortinet_wlc.yaml)                             |                                                                          |
| Fujitsu | PRIMERGY | [fujitsu_primergy.yaml](/backend/config/vendors/fujitsu_primergy.yaml) | |
| Fujitsu | 1FINITY | [fujitsu_1finity.yaml](/backend/config/vendors/fujitsu_1finity.yaml) | | 
| Garderos | GRS | [garderos_grs.yaml](/backend/config/vendors/garderos_grs.yaml) | |
| GCOM Technologies        | Broadband Network Platform Software                                                                                                         | [gcom_bnps.yaml](/backend/config/vendors/gcom_bnps.yaml)                                   |                                                                          |
| Grandstream Networks     | GSX                                                                                                                                         | [grandstream_gsx.yaml](/backend/config/vendors/grandstream_gsx.yaml)                       |  |
| Grandstream Networks     | HT8xx                                                                                                                                       | [grandstream_ht8xx.yaml](/backend/config/vendors/grandstream_ht8xx.yaml)                   | [HT8xx](#grandstream-ht8xx)                                              |
| Hatteras                 | Hatteras                                                                                                                                    | [hatteras_hatteras.yaml](/backend/config/vendors/hatteras_hatteras.yaml)                   |                                                                          |
| Hillstone Networks       | StoneOS                                                                                                                                     | [hillstone_stoneos.yaml](/backend/config/vendors/hillstone_stoneos.yaml)                   |                                                                          |
| Hirschmann               | Classic                                                                                                                                     | [hirschmann_classic.yaml](/backend/config/vendors/hirschmann_classic.yaml)                 |                                                                          |
| Hirschmann               | HiOS                                                                                                                                        | [hirschmann_hios.yaml](/backend/config/vendors/hirschmann_hios.yaml)                       |                                                                          |
| HP | BladeSystem | [hp_bladesystem.yaml](/backend/config/vendors/hp_bladesystem.yaml) | |
| HP                       | ProCurve                                                                                                                                    | [hp_procurve.yaml](/backend/config/vendors/hp_procurve.yaml)                               |                                                                          |
| HP                       | Comware                                                                                                                                     | [hp_comware.yaml](/backend/config/vendors/hp_comware.yaml)                                 |                                                                          |
| HP | MSA | [hp_msa.yaml](/backend/config/vendors/hp_msa.yaml) | |
| HP | MSM (Wireless Controller) | [hp_msm.yaml](/backend/config/vendors/hp_msm.yaml) | | 
| HP                       | Instant On 1930                                                                                                                             | [hp_instanton1930.yaml](/backend/config/vendors/hp_instanton1930.yaml)                     | See [HPE Networking Instant On 1930](#hpe-networking-instant-on-1930)    |
| H3C                      | S6520X                                                                                                                                      | [h3c_s6520x.yaml](/backend/config/vendors/h3c_s6520x.yaml)                                 |                                                                          |
| Huawei                   | VRP                                                                                                                                         | [huawei_vrp.yaml](/backend/config/vendors/huawei_vrp.yaml)                                 | Versatile Routing Platform                                               |
| Huawei                   | SmartAX series                                                                                                                              | [huawei_smartax.yaml](/backend/config/vendors/huawei_smartax.yaml)                         |                                                                          |
| Icotera                  | 6400 series                                                                                                                                 | [icotera_6400.yaml](/backend/config/vendors/icotera_6400.yaml)                             |                                                                          |
| Ingate                   | SIParator/Firewall                                                                                                                          | [ingate_siparator.yaml](/backend/config/vendors/ingate_siparator.yaml)                     | |
| IP Infusion              | OcNOS                                                                                                                                       | [ipinfusion_ocnos.yaml](/backend/config/vendors/ipinfusion_ocnos.yaml)                     |                                                                          |
| Juniper                  | JunOS                                                                                                                                       | [juniper_junos.yaml](/backend/config/vendors/juniper_junos.yaml)                           | [JunOS](#juniper-junos)                                                  |
| Juniper                  | ScreenOS (Netscreen)                                                                                                                        | [juniper_screenos.yaml](/backend/config/vendors/juniper_screenos.yaml)                     |                                                                          |
| LANCOM Systems GmbH      | LCOS                                                                                                                                        | [lancom_lcos.yaml](/backend/config/vendors/lancom_lcos.yaml)                               |                                                                          |
| Lantronix                | IT Management Gateway OS (SLC 8000, SLC 9000, EMG, SLB)                                                                                     | [lantronix_itmgos.yaml](/backend/config/vendors/lantronix_itmgos.yaml)                     | [ITMGOS](#lantronix-it-management-gateway-os)                            |
| Lenovo                   | Lenovo Network OS                                                                                                                           | [lenovo_lenovonos.yaml](/backend/config/vendors/lenovo_lenovonos.yaml)                     |                                                                          |
| Linux                    | Generic (e.g. CentOS, Debian)                                                                                                               | [linux_generic.yaml](/backend/config/vendors/linux_generic.yaml)                           | [Linux](#linux-generic)                                                  |
| Mellanox                 | MLNX-OS                                                                                                                                     | [mellanox_mlnxos.yaml](/backend/config/vendors/mellanox_mlnxos.yaml)                       |                                                                          |
| Mellanox                 | Voltaire                                                                                                                                    | [mellanox_voltaire.yaml](/backend/config/vendors/mellanox_voltaire.yaml)                   |                                                                          |
| Mikrotik                 | RouterOS                                                                                                                                    | [mikrotik_routeros.yaml](/backend/config/vendors/mikrotik_routeros.yaml)                   | [RouterOS](#mikrotik-routeros)                                           |
| Mikrotik                 | SwOS, SwOS Lite                                                                                                                             | [mikrotik_swos.yaml](/backend/config/vendors/mikrotik_swos.yaml)                           | |
| Mimosa                   | B11, C5x, C5c                                                                                                                               | [mimosa_b11.yaml](/backend/config/vendors/mimosa_b11.yaml)                                 |  |
| Motorola                 | RFS                                                                                                                                         | [motorola_rfs.yaml](/backend/config/vendors/motorola_rfs.yaml)                             |                                                                          |
| Moxa | MoxaOS | [moxa_moxaos.yaml](/backend/config/vendors/moxa_moxaos.yaml) | |
| MRV | FiberDriver | [mrv_fiberdriver.yaml](/backend/config/vendors/mrv_fiberdriver.yaml) | |
| MRV                      | MasterOS                                                                                                                                    | [mrv_masteros.yaml](/backend/config/vendors/mrv_masteros.yaml)                             |                                                                          |
| NEC | NEC IX | [nec_necix.yaml](/backend/config/vendors/nec_necix.yaml) | |
| Netgate | TNSR | [netgate_tnsr.yaml](/backend/config/vendors/netgate_tnsr.yaml) | |
| Netgear | Netgear Switches | [netgear_netgear.yaml](/backend/config/vendors/netgear_netgear.yaml) | |
| Netgear                  | Smart Managed Pro (without CLI)                                                                                              | [netgear_smartmanagedpro.yaml](/backend/config/vendors/netgear_smartmanagedpro.yaml)       | See [Netgear Smart Managed Pro](#netgear-smart-managed-pro)              |
| Netonix | WISP Switch | [netonix_netonix.yaml](/backend/config/vendors/netonix_netonix.yaml) | |
| Nokia                    | SR OS (TiMOS)                                                                                                                               | [alcatel_sros.yaml](/backend/config/vendors/alcatel_sros.yaml)                             | Same model as Alcatel-Lucent SROS                                        |
| Nokia                    | SR OS Model-Driven CLI                                                                                                                      | [nokia_srosmd.yaml](/backend/config/vendors/nokia_srosmd.yaml)                             | SR OS >= 16.1.R1 in MD-CLI mode (7705 SAR, 7210 SAS, 7450 ESS, 7750 SR, 7950 XRS, NSP) |
| OneAccess                | OneOS                                                                                                                                       | [oneaccess_oneos.yaml](/backend/config/vendors/oneaccess_oneos.yaml)                       |                                                                          |
| OneAccess                | TDRE                                                                                                                                        | [oneaccess_tdre.yaml](/backend/config/vendors/oneaccess_tdre.yaml)                         |                                                                          |
| OpenBSD                  |                                                                                                                                             | [openbsd.yaml](/backend/config/vendors/openbsd.yaml)                                       |                                                                          |
| Opengear                 | Opengear                                                                                                                                    | [opengear_opengear.yaml](/backend/config/vendors/opengear_opengear.yaml)                   |                                                                          |
| OpenWRT                  |                                                                                                                                             | [openwrt.yaml](/backend/config/vendors/openwrt.yaml)                                       |                                                                          |
| OPNsense                 |                                                                                                                                             | [opnsense.yaml](/backend/config/vendors/opnsense.yaml)                                     |                                                                          |
| Palo Alto                | PanOS                                                                                                                                       | [paloalto_panos.yaml](/backend/config/vendors/paloalto_panos.yaml)                         |                                                                          |
| Palo Alto                | PanOS (API)                                                                                                                                 | [paloalto_panosapi.yaml](/backend/config/vendors/paloalto_panosapi.yaml)                   | [PanOS API](#palo-alto-panos-api) |
| Perle                    | IOLAN Console Servers                                                                                                                       | [perle_iolan.yaml](/backend/config/vendors/perle_iolan.yaml)                               |                                                                          |
| pfSense                  |                                                                                                                                             | [pfsense.yaml](/backend/config/vendors/pfsense.yaml)                                       |                                                                          |
| PLANET                   | SG/SGS switches                                                                                                                             | [planet_sgs.yaml](/backend/config/vendors/planet_sgs.yaml)                                 |                                                                          |
| PLANET                   | WGS-4215-8P2S                                                                                                                               | [planet_wgs4215.yaml](/backend/config/vendors/planet_wgs4215.yaml)                         | Hardware and firmware version 1 only                                     |
| Pure Storage             | PurityOS                                                                                                                                    | [purestorage_purityos.yaml](/backend/config/vendors/purestorage_purityos.yaml)             |                                                                          |
| Radware                  | AlteonOS                                                                                                                                    | [radware_alteonos.yaml](/backend/config/vendors/radware_alteonos.yaml)                     |                                                                          |
| Raisecom                 | Raisecom                                                                                                                                    | [raisecom_raisecom.yaml](/backend/config/vendors/raisecom_raisecom.yaml)                   |                                                                          |
| Raritan                  | Xerus (PX3, PX4)                                                                                                                            | [raritan_xerus.yaml](/backend/config/vendors/raritan_xerus.yaml)                           |                                       |
| Riverbed                 | SteelHead                                                                                                                                   | [riverbed_steelhead.yaml](/backend/config/vendors/riverbed_steelhead.yaml)                 |                                                                          |
| RTLPlayground            | RTL8372/RTL8373 switches                                                                                                                    | [rtlplayground.yaml](/backend/config/vendors/rtlplayground.yaml)                           | |
| Ruijie Networks          | RGOS                                                                                                                                        | [ruijie_rgos.yaml](/backend/config/vendors/ruijie_rgos.yaml)                               |                                                                          |
| QTECH                    | QSW-2800, QSW-3400, QSW-3450, QSW-3500                                                                                                      | [qtech_qsw.yaml](/backend/config/vendors/qtech_qsw.yaml)                                   |                                                                          |
| Quanta                   | Quanta / VxWorks 6.6 (1.1.0.8)                                                                                                              | [quanta_quantaos.yaml](/backend/config/vendors/quanta_quantaos.yaml)                       |                                                                          |
| Siklu                    | EtherHaul                                                                                                                                   | [siklu_siklu.yaml](/backend/config/vendors/siklu_siklu.yaml)                               |                                                                          |
| Siklu                    | Multihaul TG                                                                                                                                | [siklu_siklumhtg.yaml](/backend/config/vendors/siklu_siklumhtg.yaml)                       |                                                                          |
| Shelly                   | Gen1                                                                                                                                        | [shelly_gen1.yaml](/backend/config/vendors/shelly_gen1.yaml)                               | See [Shelly](#shelly)                                                    |
| Shelly                   | Gen2, Gen3, Gen4                                                                                                                            | [shelly_gen2.yaml](/backend/config/vendors/shelly_gen2.yaml)                               | See [Shelly](#shelly)                                                    |
| Seiko Solutions          | SmartCS, SmartCS mini                                                                                                                       | [seiko_smartcs.yaml](/backend/config/vendors/seiko_smartcs.yaml)                           |                                                                          |
| SmartByte                | LT-S8228G series                                                                                                                            | [smartbyte_smartbyte.yaml](/backend/config/vendors/smartbyte_smartbyte.yaml)               |                                                                          |
| Sofinet | SOFOS | [sofinet_sofos.yaml](/backend/config/vendors/sofinet_sofos.yaml) | |
| SONiC                    | Enterprise SONiC                                                                                                                            | [sonic_enterprise.yaml](/backend/config/vendors/sonic_enterprise.yaml)                     |                                                                          |
| SonicWall                | SonicOS                                                                                                                                     | [sonicwall_sonicos.yaml](/backend/config/vendors/sonicwall_sonicos.yaml)                   | NSA series, SonicOS 6.5 and 7.x                                          |
| SNR                      | DCNOS                                                                                                                                       | [snr_dcnos.yaml](/backend/config/vendors/snr_dcnos.yaml)                                   | SNR-S300G, S2xxx, S3xxx, S4xxx                                           |
| Speedtouch               | Thomson Speedtouch                                                                                                                          | [speedtouch_speedtouch.yaml](/backend/config/vendors/speedtouch_speedtouch.yaml)           |                                                                          |
| Supermicro               | SSE-G2252, G2252P                                                                                                                           | [edgecore_edgecos.yaml](/backend/config/vendors/edgecore_edgecos.yaml)                     | Same model as Edgecore EdgeCOS                                           |
| Supermicro               | SSE-G48-TG4, SSE-G24-TG4, SSE-X24S, SSE-X24SR, SSE-X3348S, SSE-X3348SR, SSE-X3348T, SSE-X3348TR, SBM-GEM-X2C, GEM-X2C+, GEM-X3S+, XEM-X10SM | [supermicro_aricentiss.yaml](/backend/config/vendors/supermicro_aricentiss.yaml)           |                                                                          |
| Symantec                 | Blue Coat ProxySG / Security Gateway OS (SGOS)                                                                                              | [symantec_sgos.yaml](/backend/config/vendors/symantec_sgos.yaml)                           |                                                                          |
| Telco Systems            | Telco Systems T-Marc 3306                                                                                                                   | [telco_telco.yaml](/backend/config/vendors/telco_telco.yaml)                               |                                                                          |
| Trango Systems           | Trango                                                                                                                                      | [trango_trango.yaml](/backend/config/vendors/trango_trango.yaml)                           | Raw output of `sysinfo` command                                          |
| TrueNAS                  | TrueNAS                                                                                                                                     | [truenas.yaml](/backend/config/vendors/truenas.yaml)                                       | [TrueNAS](#truenas)                                                      |
| TPLink                   | TPLink & DeltaStream GPON OLT                                                                                                               | [tplink_tplink.yaml](/backend/config/vendors/tplink_tplink.yaml)                           |                                                                          |
| TPLink                   | TL-SL5428                                                                                                                                   | [edgecore_edgecos.yaml](/backend/config/vendors/edgecore_edgecos.yaml)                     | Same model as Edgecore EdgeCOS                                           |
| TPLink                   | TL-SL3428                                                                                                                                   | [dell_powerconnect.yaml](/backend/config/vendors/dell_powerconnect.yaml)                   | Same model as Dell PowerConnect                                          |
| Ubiquiti                 | AirFiber / LTU                                                                                                                                   | [ubiquiti_airfiber.yaml](/backend/config/vendors/ubiquiti_airfiber.yaml)                   |                                                                          |
| Ubiquiti                 | AirOS                                                                                                                                       | [ubiquiti_airos.yaml](/backend/config/vendors/ubiquiti_airos.yaml)                         |                                                                          |
| Ubiquiti                 | EdgeSwitch                                                                                                                                  | [ubiquiti_edgeswitch.yaml](/backend/config/vendors/ubiquiti_edgeswitch.yaml)               |                                                                          |
| Ubiquiti                 | EdgeOS                                                                                                                                      | [ubiquiti_edgeos.yaml](/backend/config/vendors/ubiquiti_edgeos.yaml)                       |                                                                          |
| Ubiquiti                 | UniFi                                                                                                                                       | [ubiquiti_unifi.yaml](/backend/config/vendors/ubiquiti_unifi.yaml)                         | [Ubiquiti](#ubiquiti)                                                    |
| Ubiquiti | UISP Switch | [ubiquiti_uispswitch.yaml](/backend/config/vendors/ubiquiti_uispswitch.yaml) | | 
| Uplink                   | EP4440-DP                                                                                                                                   | [uplink_ep4440.yaml](/backend/config/vendors/uplink_ep4440.yaml)                           | Might support all EP4440 series                                          |
| VSOL                     | GPON OLT                                                                                                                                    |                                                                                            | [vsol_gponolt.yaml](/backend/config/vendors/vsol_gponolt.yaml)           |  |
| VyOS Networks            | VyOS                                                                                                                                        | [vyos_vyos.yaml](/backend/config/vendors/vyos_vyos.yaml)                                   | Fork of Vyatta, tracking the supported versions (>= 1.4.x)               |
| Watchguard               | FirewareOS                                                                                                                                  | [watchguard_firewareos.yaml](/backend/config/vendors/watchguard_firewareos.yaml)           |
| Waystream (PacketFront)  | iBOS (Intelligent Broadband OS)                                                                                                             | [waystream_ibos.yaml](/backend/config/vendors/waystream_ibos.yaml)                         |                                                                          |
| Westell                  | Westell 8178G / 8266G                                                                                                                       | [westell_weos.yaml](/backend/config/vendors/westell_weos.yaml)                             |                                                                          |
| Westermo                 | WeOS                                                                                                                                        | [westermo_weos.yaml](/backend/config/vendors/westermo_weos.yaml)                           |                                                                          |
| Yadro                    | KornfeldOS                                                                                                                                  | [yadro_kornfeldos.yaml](/backend/config/vendors/yadro_kornfeldos.yaml)                     |                                                                          |
| YAMAHA                   | NVR/RTX Series                                                                                                                              | [yamaha_yamaha.yaml](/backend/config/vendors/yamaha_yamaha.yaml)                           |                                                                          |
| Zhone                    | OLT and MX                                                                                                                                  | [zhone_zhone.yaml](/backend/config/vendors/zhone_zhone.yaml)                               | Zhone OLT/MetroE/DSL devices (ONT uses a completely different CLI)       |
| ZPE                      | NodegridOS                                                                                                                                  | [zpe_nodegridos.yaml](/backend/config/vendors/zpe_nodegridos.yaml)                         |                                                                          |
| ZTE                      | C300 and C320 OLT                                                                                                                           | [zte_zteolt.yaml](/backend/config/vendors/zte_zteolt.yaml)                                 |                                                                          |
| Zyxel                    | NDMS                                                                                                                                        | [zyxel_ndms.yaml](/backend/config/vendors/zyxel_ndms.yaml)                                 | Zyxel Keenetic devices NDMS >= 2.0                                       |
| Zyxel                    | ZyNOS                                                                                                                                       | [zyxel_zynos.yaml](/backend/config/vendors/zyxel_zynos.yaml)                               | [ZyNOS on XGS4600 devices](#zyxel-zynos)                                 |
| Zyxel                    | ZyNOS GS-series variant                                                                                                                     | [zyxel_zynosgs.yaml](/backend/config/vendors/zyxel_zynosgs.yaml)                           |                                                                          |
| Zyxel                    | ZyNOS ADSL                                                                                                                                  | [zyxel_zynosadsl.yaml](/backend/config/vendors/zyxel_zynosadsl.yaml)                       |                                                                          |
| Zyxel                    | ZyNOS CLI                                                                                                                                   | [zyxel_zynoscli.yaml](/backend/config/vendors/zyxel_zynoscli.yaml)                         | DSLAMs, e.g. SAM1316                                                     |
| Zyxel                    | ZyNOS MGS series                                                                                                                            | [zyxel_zynosmgs.yaml](/backend/config/vendors/zyxel_zynosmgs.yaml)                         |                                                                          |
| Zyxel                    | OLT 1308                                                                                                                                    | [zyxel_1308.yaml](/backend/config/vendors/zyxel_1308.yaml)                                 | |

---

## Adtran ADVA

To ensure KiwiSSH can fetch the configuration, you have to make sure that `cli-paging` is set to `disabled` for the user that is used to connect to the ADVA devices.

### Restoring the configuration

In order to trick the device into restoring the files you need to add the following remarks as first line of the file.

```
# DO NOT EDIT THIS LINE. FILE_TYPE=CONFIGURATION_FILE
```

## Cisco AireOS

**Cisco WLC Configuration**
Create a user with read-write privilege:

`mgmtuser add kiwissh **** read-write`

KiwiSSH needs read-write privilege in order to execute `config paging disable`.

## Cisco Nexus 3550-F (ExaLink Fusion)

The Cisco Nexus 3550-F (formerly Exablaze ExaLink Fusion) is an ultra-low-latency Layer 1/2 switch platform based on FPGA technology, primarily used in high-frequency trading and HPC environments. It runs a custom Linux-based OS with a proprietary CLI and JSON RPC API.

### Device Configuration

Create a read-only user for KiwiSSH on the device:

```bash
admin@N3550-F> configure user kiwissh password <password>
admin@N3550-F> configure user kiwissh privilege read-only
```

## Cumulus Linux

With the release of Cumulus Linux 3.4.0 the platform moved the routing daemon to a fork of `Quagga` named `FRRouting`. See the below link for the release notes.

[https://support.cumulusnetworks.com/hc/en-us/articles/115011217808-Cumulus-Linux-3-4-0-Release-Notes](https://support.cumulusnetworks.com/hc/en-us/articles/115011217808-Cumulus-Linux-3-4-0-Release-Notes)

Comment out the inappropriate commands in the [cumulus_linux.yaml](/backend/config/vendors/cumulus_linux.yaml) file to avoid errors when collecting the configuration.

> [!NOTE]
> The default command set for the Cumulus Linux Vendor file is `frr` and `NCLU`.

## Dell EMC Networking OS10

Disable banner/motd

```text
banner login disable
banner motd disable
```

Add allowed commands to privilege level 4

```text
privilege exec priv-lvl 4 "show inventory"
privilege exec priv-lvl 4 "show inventory media"
privilege exec priv-lvl 4 "show running-configuration"
```

Create the user will the role sysadmin (it will see the full config, including auth info and users) and the privilege level 4

```text
username kiwissh password verysecurepassword role sysadmin priv-lvl 4
```

## Fortinet device types

There are two models for Fortinet devices:

- `fortigate`: for the FortiGate firewalls
- `fortios`: for VM-Based appliances (FortiManager, FortiADC, FortiAnalyzer...)

### User Permissions

If the default admin user isn't used to fetch the config, make sure the user has the necessary permissions to access all required configuration sections.

```bash
config system accprofile
    edit <profile>
        set cli-get enable
        set cli-show enable
        set cli-config enable
    next
end
```

### Notes for both device types

#### Configuration changes / hiding passwords

FortiGate and FortiOS re-encrypt their passwords every time the configuration is shown. This results in a lot of apparent configuration changes on every pull.

To avoid this, enable the redaction feature inside the vendor YAML file (`redaction.enabled: true`) or per group/node in `kiwissh.yaml` (`redaction: true`). This will replace all passwords with a fixed string, so the configuration will only change when there are actual changes to the configuration.

## Grandstream HT8xx

You need to have enabled access to device by SSH. Connection using user/password for retrieve the configuration containing XML file with all params stored in device memory.

Tested on hardware: v1 and software version: 1.0.61.2.

## HPE Aruba Networking

HPE Aruba offers various networking devices with different operating systems.

### HPE Aruba Networking Instant Mode (Aruba Instant)

[Aruba Instant](https://arubanetworking.hpe.com/techdocs/ArubaDocPortal/content/cons-instant-home.htm) runs on IAPs (Instant Access points).

KiwiSSH uses [aruba_iap.yaml](/backend/config/vendors/aruba_iap.yaml). When run on the virtual WLAN controller, it will also collect the list of the WLAN-AP linked to the controller.

The aosw model for AOS 8 used to be used for Aruba Instant, but it does not work as well and may stop working in the future.

### HPE Aruba Networking Wireless Operating System 8 (AOS 8)

[AOS 8](https://arubanetworking.hpe.com/techdocs/ArubaDocPortal/content/cons-aos-home.htm) runs on WLAN controllers (mobility controllers) and controller-managed access points.

Use [aruba_aosw.yaml](/backend/config/vendors/aruba_aosw.yaml).

### HPE Aruba Networking CX Switch Operating System (AOS-CX)

[AOS-CX](https://arubanetworking.hpe.com/techdocs/AOS-CX/help_portal/Content/home.htm) is the operating system for the newer CX-Series.

Use [aruba_aoscx.yaml](/backend/config/vendors/aruba_aoscx.yaml).

## HPE Networking Instant On 1930

The Instant On 1930 switches (formerly Aruba Instant On) have no CLI. KiwiSSH logs in to the web interface, downloads the startup-config and logs out. Changes that haven't been saved on the switch are not part of the backup.

Use `protocol: http`. HTTPS doesn't work, because the switch doesn't close TLS connections properly.

> [!WARNING]
> The connection is not encrypted. The switch only encrypts the credentials (if password encryption is enabled, which is the default), but not the configuration.

## Juniper JunOS

In order to be able to reach the devices via SSH, follow the steps below:

Create login class `cfg-view`:

```bash
set system login class cfg-view permissions view-configuration
set system login class cfg-view allow-commands "(show)|(set cli screen-length)|(set cli screen-width)"
set system login class cfg-view deny-commands "(clear)|(file)|(file show)|(help)|(load)|(monitor)|(op)|(request)|(save)|(set)|(start)|(test)"
set system login class cfg-view deny-configuration all
```

Create a user with `cfg-view` class set:

```bash
set system login user kiwissh class cfg-view
set system login user kiwissh authentication plain-text-password "yourpasswordhere"
```

## Lantronix IT Management Gateway OS

Backs up Lantronix console servers and gateways that run the IT Management Gateway OS CLI: SLC 8000, SLC 9000, EMG 8500/7500 and SLB.

The configuration is the device's own export, `admin config commands copypaste`: a list of CLI commands that the device restores with `admin config batch`. KiwiSSH answers the export's confirmation prompt with `yes` and stores `admin version` (hardware, firmware, installed modules) as metadata.

> [!WARNING]
> SLC 9000 units accept SSH logins only through keyboard-interactive authentication. KiwiSSH tries it first per default.

### Hiding secrets

The export prints passwords, community strings and other secrets in cleartext. Turn on redaction (`groups.<group>.redaction: true`, `nodes.<device_name>.redaction: true` or `processing.redaction.enabled: true` in the vendor file) so they are replaced before the configuration is saved:

- secrets the export writes on the two lines after their command, such as `set tacacs+ secret`, `set snmp v3password`, `set ldap bindpassword`, `admin ftp password`, `set site chapsecret <site>` and the per-port and USB modem CHAP and dial-out passwords
- SNMP read, write and trap communities, including the community of trap event actions
- local user password hashes

## Linux (generic)

Backs up the persistent system configuration (hostname, hosts, interfaces, routes, resolver, users and groups) of a Linux host. Normal user rights are enough. To run the commands as root, uncomment the `su -` step in [linux_generic.yaml](/backend/config/vendors/linux_generic.yaml) and set the root password as the device's `enable_password`.

To back up more files (e.g. a firewall configuration), add further `cat` commands to the vendor file.

## MikroTik RouterOS

RouterOS 7.12 and later support ED25519 keys.

Create a key pair, save the public key (id_ed25519.pub) and save it on flash. Create a user and attach the public key.

```bash
[admin@mikrotik] > /user add name=kiwissh group=read disabled=no
[admin@mikrotik] > /user ssh-keys import public-key-file=id_ed25519.pub user=kiwissh
```

KiwiSSH can now retrieve your configuration!

## Netgear Smart Managed Pro

Some Smart Managed Pro switches (e.g. XS712Tv2) can only be managed via their web interface. KiwiSSH logs in, exports the startup-config as text ("Maintenance > Export > HTTP File Export") and logs out. The export doesn't change the configuration of the switch. Changes that haven't been saved on the switch are not part of the backup.

Use `protocol: http` or `protocol: https`. Only the password is used, the username is ignored. KiwiSSH can't detect a wrong password during the login, the backup fails at the `startup-config` request instead. For Netgear switches with a CLI, use [netgear_netgear.yaml](/backend/config/vendors/netgear_netgear.yaml) instead.

## Palo Alto PanOS API

Backs up the XML configuration via the XML API. The backup can be imported again as configuration. KiwiSSH generates an API key with the device credentials and exports the configuration with it. Works for PanOS and Panorama.

Create a user with the `Superuser (read-only)` admin role for KiwiSSH and use `protocol: https`.

## Shelly

Backs up Shelly devices as JSON via their local HTTP API, without Shelly Cloud and with read-only requests. Use `protocol: http` and the vendor for the generation of the device:

- `shelly_gen1`: settings and action URLs. If authentication is enabled, use the username and password of the device.
- `shelly_gen2`: Gen2, Gen3 and Gen4. Configuration, BTHome and virtual components, sensor add-on, schedules, webhooks and scripts. The username is always `admin`, so only the password is used. Sections the device doesn't support are skipped.

Runtime state (relay states, measurements, clock, revision counters) is not stored. To also back up the key-value storage (KVS), uncomment the `KVS.GetMany` request in [shelly_gen2.yaml](/backend/config/vendors/shelly_gen2.yaml).

> [!WARNING]
> The connection is not encrypted. On Gen1 devices, the credentials are sent in cleartext, even if authentication is disabled on the device. Only back up the devices over a trusted network.
>
> Redaction hides passwords, keys and credentials in URLs, but can't find every secret in the source code of scripts. Remove the `Script.GetCode` request if the code must not be stored.

> [!NOTE]
> - Devices don't return write-only secrets, such as the Wi-Fi password of Gen2+ devices. Set them again after a restore.
> - Battery-powered devices only answer while they are awake.
> - The brightness and color of Gen1 lights are part of their settings, so changing them produces a new version.

## TrueNAS

The TrueNAS vendor YAML file currently uses the `sqlite3` command without `sudo` to fetch the configuration from the database. For TrueNAS SCALE machines, make sure the user you use to connect can run this command, or if needed, with passwordless `sudo`. Add the following to your sudoers file via `sudo visudo`:

`kiwissh ALL=(ALL) NOPASSWD: /usr/bin/sqlite3 file\:///data/freenas-v1.db?mode\=ro&immutable\=1 .dump`

## Ubiquiti

In order to be able to reach the devices via SSH, follow the steps below:

> [!NOTE]
> Based on UniFi Network v10.2.105

1. Go to "UniFi Devices"
2. In the bottom left corner click on "Device Updates and Settings"
3. Extand "Device SSH Settings" at the bottom of the side panel
4. Check "Device SSH Authentication"
5. Document the SSH username and password you set here in the kiwissh config file for the device(s) you want to backup

> [!WARNING]
> In order to connect to the Gateway, you'll need to enable SSH access via the Control Plane.

## Zyxel ZyNOS

### SSH/TelNet

Below is the table from the XGS4600 CLI Reference Guide (Version 3.79~4.50 Edition 1, 07/2017)

> [!NOTE]
> Level 3 will not allow `show running-config`!

| Privilege Level | Types of commands at this privilege level                                                                                                                                                                                    |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0               | Display basic system information.                                                                                                                                                                                            |
| 3               | Display configuration or status.                                                                                                                                                                                             |
| 13              | Configure features except for login accounts, SNMP user accounts, the authentication method sequence and authorization settings, multiple logins, administrator and enable passwords, and configuration information display. |
| 14              | Configure login accounts, SNMP user accounts, the authentication method sequence and authorization settings, multiple logins, and administrator and enable passwords, and display configuration information.                 |
