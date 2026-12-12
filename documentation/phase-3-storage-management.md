# Phase 3 – Storage Management

## 1. Objective
Implement and practise enterprise-style Linux storage administration
using AlmaLinux 9.8.

## 2. Storage Discovery
Inspected existing disks, partitions, filesystems, mount points,
LVM configuration and /etc/fstab.

Commands:
- lsblk
- lsblk -f
- blkid
- fdisk -l
- findmnt
- df -hT
- pvs
- vgs
- lvs

Existing storage was inspected and preserved.

## 3. Disk Partitioning and XFS

Created a temporary disk image and attached it as a loop device.

Practical tasks:
- Created an MBR partition using fdisk.
- Refreshed the partition table using partprobe.
- Created an XFS filesystem using mkfs.xfs.
- Mounted and unmounted the filesystem.
- Verified filesystem UUID using blkid.

## 4. Persistent Mount Configuration

Configured UUID-based mounting through /etc/fstab.

Validated configuration using:
- findmnt --verify --verbose
- mount -a
- findmnt

The temporary fstab entry was removed during cleanup.

## 5. LVM Administration

Created two temporary disk images and attached them as loop devices.

Tasks completed:
- Created Physical Volumes using pvcreate.
- Created Volume Group nexora_vg using vgcreate.
- Created Logical Volume nexora_data using lvcreate.
- Formatted the logical volume with XFS.
- Mounted the filesystem.

## 6. Logical Volume Expansion

Expanded nexora_data from 400 MB to 600 MB.

Commands:
- lvextend -L 600M
- xfs_growfs

Verified the expanded filesystem using df -hT.

The existing company-data.txt file remained intact.

## 7. Storage Monitoring

Practised:
- df -hT – Filesystem capacity and usage.
- du -sh – Directory disk usage.
- du -ah – File and directory usage.
- df -i – Inode utilisation.
- sort -h – Sorting storage usage.

Created a temporary 10 MB test file using dd and /dev/zero.

## 8. Troubleshooting Knowledge

Studied:
- Identifying large files and directories.
- Understanding disk-space exhaustion.
- Understanding inode exhaustion.
- Checking filesystem mount status.
- Verifying LVM capacity.
- Investigating filesystem usage.

## 9. Cleanup and Verification

Removed temporary lab resources in the correct order:
1. Unmounted test filesystems.
2. Removed the test logical volume.
3. Removed the test volume group.
4. Removed physical volume metadata.
5. Detached loop devices.
6. Removed the temporary fstab entry.
7. Deleted temporary disk-image files.

Verified that the original almalinux and oracle_vg
volume groups remained intact.

Existing /data, /oracle and /BigData filesystems were preserved.

## 10. Outcome

Successfully completed practical exercises covering Linux
disk management, XFS, persistent mounts, LVM administration,
storage expansion, monitoring and troubleshooting.

Environment: AlmaLinux 9.8 on VirtualBox.

This is an independently developed enterprise-style Linux
administration lab for learning and portfolio demonstration.
