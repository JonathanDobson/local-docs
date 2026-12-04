# Microsoft Entra — docs snapshot 2026-12-02

Microsoft Entra is Microsoft's identity and access family; **Microsoft Entra ID** is the
cloud directory and sign-in service formerly called Azure Active Directory (Azure AD).
Entra is a cloud service with no versioned docs, so this set is a snapshot of the
`docs/` folder of [MicrosoftDocs/entra-docs](https://github.com/MicrosoftDocs/entra-docs)
(the source of learn.microsoft.com/entra) on `main` at commit `28951df` (2026-12-02).
Include files have been inlined and FAQ/HowTo YAML pages rendered to Markdown; images are
not included. See `manifest.json` for what is missing (notably the Microsoft Graph API
reference and the MSAL library references).

## Layout (`content/`)

| Folder | What it holds |
|---|---|
| `fundamentals/` | What Entra is, licensing, the Azure AD → Entra rename (`new-name.md`), tenant basics |
| `identity/` | Entra ID admin docs, one subfolder per feature (below) |
| `identity/authentication/` | Authentication methods, MFA, passkeys/FIDO2, SSPR, Authenticator, Temporary Access Pass |
| `identity/conditional-access/` | Conditional Access policies, conditions, grant/session controls, templates |
| `identity/users/` | Users, groups, dynamic membership, licensing, guest settings |
| `identity/enterprise-apps/`, `saas-apps/` | Enterprise applications, SSO (SAML/OIDC), consent, per-SaaS-app tutorials |
| `identity/app-provisioning/` | SCIM provisioning to and from apps |
| `identity/app-proxy/` | Application Proxy (publishing on-premises apps) |
| `identity/devices/` | Entra join/registration, hybrid join, device settings |
| `identity/hybrid/` | Entra Connect (`connect/`) and Cloud Sync (`cloud-sync/`) from on-premises AD |
| `identity/role-based-access-control/` | Built-in roles, custom roles, administrative units |
| `identity/managed-identities-azure-resources/` | Managed identities for Azure resources |
| `identity/monitoring-health/` | Sign-in, audit and provisioning logs, diagnostic settings, workbooks |
| `identity/domain-services/`, `multi-tenant-organizations/` | Entra Domain Services; multitenant organizations |
| `identity-platform/` | Developer docs: app registration, OAuth 2.0/OIDC protocols, tokens and claims, MSAL, permissions/consent, error codes |
| `external-id/` | External ID: B2B collaboration, customer (CIAM) tenants, user flows |
| `id-governance/` | Entitlement management, access reviews, lifecycle workflows, PIM, tenant governance |
| `id-protection/` | ID Protection: user and sign-in risk, risk policies |
| `workload-id/` | Workload identities, workload identity federation |
| `global-secure-access/` | Internet Access / Private Access (Security Service Edge) |
| `verified-id/`, `agent-id/`, `backup/`, `security-copilot/` | Verified ID, Agent ID, Entra Backup, Security Copilot in Entra |
| `architecture/`, `standards/` | Architecture and deployment guidance; compliance standards (FedRAMP, NIST, etc.) |
| `release-notes/` | Every "what's new" page, renamed `<area>-<page>.md`; the product changelog is `fundamentals-whats-new.md` (+ `-archive`) |

## Where to look for…

| Task | Start at |
|---|---|
| Register an app | `identity-platform/quickstart-register-app.md` |
| Authorization code flow (+PKCE) | `identity-platform/v2-oauth2-auth-code-flow.md` |
| Client credentials (daemon/service) | `identity-platform/v2-oauth2-client-creds-grant-flow.md` |
| OpenID Connect, endpoints, discovery | `identity-platform/v2-protocols-oidc.md`, `scopes-oidc.md` |
| Access/ID/refresh token contents and validation | `identity-platform/access-tokens.md`, `id-tokens.md`, `refresh-tokens.md` |
| Add claims to tokens | `identity-platform/optional-claims.md`, `optional-claims-reference.md` |
| Permissions, scopes and admin consent | `identity-platform/permissions-consent-overview.md` |
| Certificate / federated credentials instead of secrets | `identity-platform/certificate-credentials.md`, `workload-id/workload-identity-federation.md` |
| App manifest attributes | `identity-platform/reference-app-manifest.md` |
| `AADSTS` error codes | `identity-platform/reference-error-codes.md` |
| Choosing an MSAL library | `identity-platform/msal-overview.md` |
| Conditional Access concepts and policy building | `identity/conditional-access/overview.md`, `concept-conditional-access-policies.md` |
| Authentication methods, passkeys | `identity/authentication/concept-authentication-methods-manage.md`, `concept-authentication-passkeys-fido2.md` |
| Admin role permissions | `identity/role-based-access-control/permissions-reference.md` |
| Sign-in logs | `identity/monitoring-health/concept-sign-ins.md` |
| Syncing on-premises AD | `identity/hybrid/connect/how-to-connect-install-roadmap.md`, `identity/hybrid/cloud-sync/` |
| What changed recently | `release-notes/fundamentals-whats-new.md` |

## Version notes

- No version numbers: pages carry an `ms.date` in front matter (last review date). The
  monthly changelog in `release-notes/fundamentals-whats-new.md` covers the last six months
  and goes up to June 2026; older entries are in `fundamentals-whats-new-archive.md`.
- Azure AD was renamed Microsoft Entra ID; `fundamentals/new-name.md` maps old names to new.
  The AzureAD and MSOnline PowerShell modules are deprecated in favour of Microsoft Graph
  PowerShell and Microsoft Entra PowerShell — many pages show both.
- External ID (`external-id/`) is the successor for customer identity; the overview
  compares it with Azure AD B2C, whose docs are not in this set.

## Search tips

- Microsoft's names: *tenant* (a directory instance), *app registration* vs *enterprise
  application* (= *service principal*), *workforce* vs *external* tenant, *Conditional
  Access* (policy engine), *PIM* (Privileged Identity Management), *SSPR* (self-service
  password reset), *TAP* (Temporary Access Pass), *CIAM* (customer identity).
- Error codes are `AADSTS` + number (e.g. `AADSTS50076`).
- Endpoints are written `https://login.microsoftonline.com/{tenant}/v2.0`.
- Pages may contain several variants under `:::zone pivot="portal"`, `"ms-graph"`,
  `"ms-powershell"` or `"entra-powershell"`.
- Links use Learn paths: `~/identity/...` is `content/identity/...`; `/graph/api/...`
  points to the Graph reference, which is not in this set.
