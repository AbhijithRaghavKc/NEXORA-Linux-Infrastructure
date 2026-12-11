# NEXORA – Phase 2: User, Group and Access Management

## 1. Objective

Implement centralised departmental user and group management with controlled access to company directories and shared resources.

The lab represents Nexora Technologies, a fictional organisation with five departments and 100 employees.

## 2. Department Structure

| Department | Planned Employees | Linux Group |
|---|---:|---|
| IT | 15 | nexora_it |
| HR | 15 | nexora_hr |
| Finance | 20 | nexora_finance |
| Operations | 30 | nexora_ops |
| Management | 20 | nexora_management |

## 3. Representative Employee Accounts

| Username | UID | Primary Group |
|---|---:|---|
| nexora_it01 | 2010 | nexora_it |
| nexora_hr01 | 2011 | nexora_hr |
| nexora_fin01 | 2012 | nexora_finance |
| nexora_ops01 | 2013 | nexora_ops |
| nexora_mgr01 | 2014 | nexora_management |

All five accounts are members of the supplementary group nexora_shared.

## 4. Directory Structure

```text
/srv/nexora/
├── departments/
│   ├── IT/
│   ├── HR/
│   ├── FINANCE/
│   ├── OPERATIONS/
│   └── MANAGEMENT/
├── shared/
├── applications/
├── database/
├── backups/
└── documentation/
## 5. Ownership and Permissions

Departmental directories use root as owner and their respective departmental group.

Permission mode: 2770

- Owner: Read, write and execute.
- Group: Read, write and execute.
- Others: No access.
- SetGID: Newly created contents inherit the directory group.

## 6. Default ACL Configuration

Default ACLs were configured for all five departmental directories.

Each department's group receives default rwx permissions.

The shared directory uses the nexora_shared group with default ACL permissions.

This supports collaboration while restricting access to unauthorised users.

## 7. Shared Resource Management

A supplementary group named nexora_shared was created.

All five representative employee accounts were added to this group.

Directory ownership:
- Owner: root
- Group: nexora_shared
- Permissions: 2770

Default ACLs allow authorised group members to collaborate on shared files.

## 8. Access Control Testing

| Test | Result |
|---|---|
| HR employee creates HR file | PASS |
| HR employee attempts Finance access | BLOCKED |
| Finance employee creates Finance file | PASS |
| Operations employee creates Operations file | PASS |
| Management employee creates Management file | PASS |
| HR creates shared file | PASS |
| Finance modifies HR-created shared file | PASS |
| Unauthorised account reads shared file | BLOCKED |

Note: The IT account's direct file-creation test remains pending.

## 9. Security Concepts Implemented

- Linux user and group administration
- File ownership
- Linux permission modes
- SetGID
- Access Control Lists (ACLs)
- Default ACL inheritance
- Principle of least privilege
- Departmental access isolation
- Controlled cross-department collaboration

## 10. Outcome

The NEXORA lab now has a departmental access-control structure with five representative employee accounts, departmental groups, restricted directory permissions and a shared-resource mechanism.

Access-control tests demonstrated departmental isolation and authorised cross-department collaboration.

This is a representative enterprise-style lab implementation, not a production deployment.

## 11. Next Phase

Phase 3: Storage Management and Permission Management.
