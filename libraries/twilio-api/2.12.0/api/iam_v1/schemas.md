# Twilio - Iam 1.0.0 — schemas

## accounts_enum_status

Type: string enum: active, suspended, closed

## accounts_enum_type

Type: string enum: Trial, Full

## iam.v1.AcceptRequestToJoinOrgResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `executionSid` | string (WorkflowExecutionSid) |  | The SID of the workflow that will handle accepting the join request |

## iam.v1.AccountInvitationCreateResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `results` | array of object |  |  |

## iam.v1.AccountInvitationRequest

Invite users to the account of the access token. The account is taken from the token and cannot be set in the body.

| Field | Type | Required | Description |
|---|---|---|---|
| `emails` | array of string | yes | Email addresses to invite. An address that is not valid is reported for that email in the response, not as a 400. |
| `roleSids` | array of string (IamRoleSid) | yes |  |

## iam.v1.AccountInvitationRole

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string (IamRoleSid) |  |  |
| `name` | string |  |  |
| `description` | string |  |  |

## iam.v1.AccountInvitationValidateResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `success` | boolean |  |  |
| `emails` | array of object |  |  |

## iam.v1.Accounts.ChangeAccountOwnerRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `emailAddress` | string (email) |  | New owner's email address |

## iam.v1.Accounts.ChangeAccountOwnerResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `executionSid` | string (WorkflowExecutionSid) |  | The SID of the workflow that will handle the account ownership change |

## iam.v1.Accounts.CreationStatusResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `operationId` | string |  | ID of the operation |
| `ownerId` | string |  | The owner of the account to be provisioned. |
| `status` | string enum: PENDING, IN_PROGRESS, SUCCEEDED, FAILED |  | The current status of the account provisioning operation |
| `accountId` | string |  | The ID of the provisioned account (only available when status is SUCCEEDED) |
| `error` | object |  |  |

## iam.v1.BatchDownloadUrl

| Field | Type | Required | Description |
|---|---|---|---|
| `downloadUrl` | string | yes | A pre-signed, time-limited S3 URL for the CSV. The lifetime is short and server-configured; read `expiresAt` rather than assuming a fixed duration. |
| `expiresAt` | string (date-time) | yes | The time the pre-signed URL stops being valid, given in RFC 3339 format. |

## iam.v1.ChallengeMethod

The method used to challenge the user (e.g. “SMS”, “TOTP”).

Type: string enum: voice, sms, totp

## iam.v1.ChangeAccountOwnerRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `newOwnerSid` | string (UserSid) |  | The SID of the new owner to transfer the account to |

## iam.v1.ChangeAccountOwnerResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `executionSid` | string (WorkflowExecutionSid) |  | The SID of the workflow that will handle the account ownership change |

## iam.v1.CreateAccountRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `ownerId` | string | yes | The owner of the account to be provisioned. |
| `friendlyName` | string | yes |  |
| `tags` | object |  |  |

## iam.v1.CreateDomainResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string (DomainVerificationSid) |  | Unique Twilio domain sid |
| `token` | string |  | Verification token for the domain |

## iam.v1.CreateSubaccountBatchRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `workflowType` | `iam.v1.SubaccountBatchWorkflowType` | yes |  |
| `subaccountIds` | array of string | yes | The subaccount IDs to act on. A maximum of 1000 may be submitted per batch. |

## iam.v1.CreateSubaccountRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `parentAccountId` | string | yes | The parent account ID of the subaccount to be provisioned. |
| `friendlyName` | string | yes |  |
| `tags` | object |  |  |

## iam.v1.DisconnectSocialIdentityRequest

Request to disconnect a social identity provider from the authenticated user's account

| Field | Type | Required | Description |
|---|---|---|---|
| `provider` | string | yes | The social identity provider to disconnect (e.g. google-oauth2, github, apple) |

## iam.v1.Domain

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string (DomainVerificationSid) |  | Unique Twilio domain sid |
| `name` | string |  | Name of the domain |
| `token` | string |  | Verification token for the domain |
| `status` | string enum: unverified, verified, verified-uncertain |  | Status of the domain |
| `verificationType` | string enum: dns, https, manual |  | Type of verification used for the domain |
| `dateCreated` | string (date-time) |  | Creation date of the domain |
| `dateLastVerification` | string (date-time) |  | Date where the domain was last verified |
| `daysLeftToReverify` | integer |  | Days left to re-verify until this domain gets back into 'unverified' state. Only applicable to domains in 'verified-uncertain' state |
| `verifiedByAnotherResource` | boolean |  | Whether the domain is verified by another resource. Only applicable to domains in 'verified' state |

## iam.v1.EmailChangeInitiateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `newEmail` | string (email) |  | The new email address |

## iam.v1.EmailChangeInitiateResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `notificationSid` | string (IdentityNotificationSid) |  | Unique Twilio notification sid |

## iam.v1.EmailChangeResendRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `notificationSid` | string (IdentityNotificationSid) |  | Unique Twilio notification sid |

## iam.v1.EmailChangeVerifyRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `notificationSid` | string (IdentityNotificationSid) |  | Unique Twilio notification sid |
| `code` | string |  | The verification code sent to the new email address |

## iam.v1.ExternalUser

| Field | Type | Required | Description |
|---|---|---|---|
| `organizationSid` | string (OrganizationSid) |  | Unique Twilio organization sid |
| `userSid` | string (UserSid) |  | Unique Twilio user sid |
| `firstName` | string |  | User first name |
| `lastName` | string |  | User last name |
| `email` | string (email) |  | User email address |
| `status` | string enum: active, inactive, suspended |  |  |

## iam.v1.ImportUsersRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `userSids` | array of string (UserSid) |  | SIDs of the users to import |
| `domainSids` | array of string (DomainVerificationSid) |  | SIDs of the organization domains whose eligible users should be imported |
| `notifyUsers` | boolean |  | Whether to notify imported users by email |

## iam.v1.ImportUsersRun

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | Unique identifier for the import run |
| `organizationSid` | string (OrganizationSid) |  | Unique Twilio organization sid |
| `status` | string enum: PENDING, RUNNING, FINISHED, FAILED |  | Status of the import run |
| `numUsersImported` | integer |  | Number of users successfully imported |
| `numUsersNotImported` | integer |  | Number of users that were not imported |
| `startDate` | string (date-time) |  | Start date and time of the import run |
| `finishDate` | string (date-time) |  | Finish date and time of the import run |

## iam.v1.ImportUsersRunUser

| Field | Type | Required | Description |
|---|---|---|---|
| `userSid` | string (UserSid) |  | Unique Twilio user sid |
| `imported` | boolean |  | Whether the user was successfully imported |
| `details` | string |  | Additional details about the import result for this user, e.g. a failure reason |

## iam.v1.ImportableUser

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string (UserSid) |  | Unique Twilio user sid |
| `displayName` | string |  | Display name of the eligible user |
| `primaryEmailAddress` | string |  | Primary email address of the eligible user |

## iam.v1.ImportableUsersCount

| Field | Type | Required | Description |
|---|---|---|---|
| `domainName` | string |  | The name of the organization domain |
| `userCount` | integer (int32) |  | The number of users that can be imported into the organization |

## iam.v1.InvitedAccount

| Field | Type | Required | Description |
|---|---|---|---|
| `notificationSid` | string (IdentityNotificationSid) |  | Unique Twilio notification sid |
| `accountSid` | string (AccountSid) |  | Unique Twilio account sid |
| `friendlyName` | string |  | Friendly name of the account |
| `senderFirstName` | string |  | First name of the sender who invited the account |
| `senderLastName` | string |  | Last name of the sender who invited the account |
| `senderEmail` | string (email) |  | Email of the sender who invited the account |
| `dateCreated` | string (date-time) |  | The date and time of the invitation creation |
| `totalSends` | integer (int32) |  | Total number of invitations sent |
| `dateLastSent` | string (date-time) |  | The date and time of the last invitation sent |
| `tokenExpired` | boolean |  | Whether the invitation token has expired |
| `canResend` | boolean |  | Whether the invitation can be resent |
| `canResendReason` | string enum: resend_throttle, resend_expired, resend_max_threshold_reached |  | Reason why the invitation cannot be resent, if applicable |

## iam.v1.InvitedUser

| Field | Type | Required | Description |
|---|---|---|---|
| `notificationSid` | string |  |  |
| `email` | string (email) |  |  |
| `senderFirstName` | string |  |  |
| `senderLastName` | string |  |  |
| `senderEmail` | string (email) |  |  |
| `dateCreated` | string (date-time) |  |  |
| `totalSends` | integer |  |  |
| `dateLastSent` | string (date-time) |  |  |
| `tokenExpired` | boolean |  |  |
| `canResend` | boolean |  |  |
| `canResendReason` | string |  |  |
| `roleAssignments` | array of object |  |  |

## iam.v1.IsvClassificationAccount

A field is absent when its data is missing; UNKNOWN is a value, not an absence

| Field | Type | Required | Description |
|---|---|---|---|
| `pcp` | object |  | The classification from the approved PCP |
| `preclassification` | object |  | The classification from the research of the account's email domain |

## iam.v1.Limit

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string enum: LIMIT_REACHED, LIMIT_REACHED_TRIAL_ACCOUNT_UNVERIFIED_DOMAIN, OK |  | Limit status |

## iam.v1.ManagedAccountOrganizationResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `organizationSid` | string (OrganizationSid) |  | Unique Twilio organization sid |

## iam.v1.ManagedUser

| Field | Type | Required | Description |
|---|---|---|---|
| `organizationSid` | string (OrganizationSid) |  | Unique Twilio organization sid |
| `userSid` | string (UserSid) |  | Unique Twilio user sid |
| `firstName` | string |  | User first name |
| `lastName` | string |  | User last name |
| `email` | string (email) |  | User email address |
| `status` | string enum: active, inactive, suspended |  |  |
| `sso` | boolean |  | Whether the user has SSO enabled |
| `emailDomainVerified` | boolean |  | Whether the user's email domain is verified by the organization |
| `hasSocialConnection` | boolean |  | Whether the user has a social login connection, for example Google |

## iam.v1.ManagedUserWithRoleAssignments

| Field | Type | Required | Description |
|---|---|---|---|
| `organizationSid` | string (OrganizationSid) |  | Unique Twilio organization sid |
| `userSid` | string (UserSid) |  | Unique Twilio user sid |
| `email` | string (email) |  | User email address |
| `name` | string |  | User name |
| `status` | string enum: active, inactive, suspended |  |  |
| `ssoEnabled` | boolean |  | Whether the user has SSO enabled |
| `roleAssignments` | array of object |  | List of role assignments for the user |

## iam.v1.MfaInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `phoneNumber` | string |  | The user’s phone number. |
| `phoneVerified` | boolean |  | Whether the phone number has been verified. |
| `challengeMethod` | `iam.v1.ChallengeMethod` |  |  |
| `totpVerified` | boolean |  | Whether TOTP setup has been verified. |
| `enrolledInMfa` | boolean |  | Whether the user is enrolled in any MFA. |
| `canEnrollInTotp` | boolean |  | Whether the user is allowed to enroll in TOTP. |
| `isSSO` | boolean |  | Whether the user authenticated via SSO. |
| `isMfaDisabled` | boolean |  | Whether MFA is disabled for this user. |
| `isRecoveryCodeGenerated` | boolean |  | Whether a recovery code has been generated for the user. |

## iam.v1.MfaRegenerateRecoveryTokenResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `RecoveryToken` | string |  |  |

## iam.v1.MfaTotpQrCodeUrlResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `otpAuthQrCodeUrl` | string |  | The QrCodeUrl of the TOTP factor |

## iam.v1.MfaTotpToken

| Field | Type | Required | Description |
|---|---|---|---|
| `Token` | string |  | A TOTP token generated by an authenticator app. |

## iam.v1.OneConsoleProvisioningStatus

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string enum: pending, in-progress, completed, failed |  |  |

## iam.v1.Operation

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string |  | ID of the operation |
| `parentId` | string |  | ID of the operation's parent operation, if applicable |
| `type` | string |  | The type of the operation. |
| `state` | string enum: PENDING, IN_PROGRESS, SUCCEEDED, FAILED |  |  |
| `dateCreated` | string (date-time) |  | The date that this Operation was created, given in RFC 2822 format. |
| `dateCompleted` | string (date-time) |  | The date that the Operation was completed, if applicable. |
| `meta` | object |  |  |
| `input` | object |  | A polymorphic input object. Fields vary depending on the operation. |
| `result` | object |  | A polymorphic result object. Fields vary depending on the operation. Common fields include: - `resourceId`: string |
| `error` | object |  |  |

## iam.v1.Organization

| Field | Type | Required | Description |
|---|---|---|---|
| `organizationSid` | string (OrganizationSid) |  | Unique Twilio organization sid |
| `friendlyName` | string |  | Organization friendly name |
| `domainSignupType` | string enum: INVITATION_ONLY, AUTO_MEMBERSHIP, NO_MEMBERSHIP |  | User sign-up type for Organization domains |
| `dateCreated` | string (date-time) |  | Creation date of the organization |

## iam.v1.OrganizationFeatures

| Field | Type | Required | Description |
|---|---|---|---|
| `enabledFeatures` | array of string |  | List of features enabled for the organization |

## iam.v1.OrganizationToJoin

| Field | Type | Required | Description |
|---|---|---|---|
| `organizationSid` | string (OrganizationSid) |  | Unique Twilio organization sid |
| `name` | string |  | Friendly name of the organization |
| `ownerEmail` | string |  | Email address of the organization owner |
| `domainVerified` | boolean |  | Whether the organization has verified the domain |

## iam.v1.OrganizationUpdateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string |  | Organization friendly name |
| `domainSignupType` | string enum: INVITATION_ONLY, AUTO_MEMBERSHIP, NO_MEMBERSHIP |  | User sign-up type for Organization domains |

## iam.v1.PostLoginActionAuthenticationContext

How the session authenticated

| Field | Type | Required | Description |
|---|---|---|---|
| `acr` | string |  | The authentication context class reference the login satisfied |
| `amr` | array of string |  | The authentication factors the user completed, as RFC 8176 authentication method reference values (e.g. pwd, otp, mfa) |
| `methods` | array of `iam.v1.PostLoginActionMethod` |  | The completed factors and the identifier each resolved, in completion order |

## iam.v1.PostLoginActionMethod

One factor the session completed, in completion order

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | The credential type, e.g. password, email, oauth |
| `identifier` | string |  | The contact value the factor resolved, from the user's verified factor directory. Omitted together with identifierType when the factor resolved none, e.g. a passkey login |
| `identifierType` | string |  | The kind of identifier, e.g. email or phone |
| `completedAt` | string (date-time) |  | RFC 3339 timestamp the factor completed at |

## iam.v1.PostLoginActionOAuthContext

Details of the OAuth authorization request the user is logging in for

| Field | Type | Required | Description |
|---|---|---|---|
| `clientId` | string |  | The OAuth client the user is authenticating to |
| `scope` | string |  | The space-delimited scopes requested by the client |
| `authorizationDetails` | array of object |  | RFC 9396 authorization_details sent with the authorization request, if any |

## iam.v1.PostLoginActionRequest

The auth_flow.checkpoint webhook payload Whitney sends for a post-login action

| Field | Type | Required | Description |
|---|---|---|---|
| `version` | string |  | The version of the Whitney webhook payload contract |
| `event` | string |  | The Whitney event name (e.g. auth_flow.checkpoint) |
| `accountSid` | string |  | The Twilio account SID associated with the login |
| `nodeId` | string |  | The Whitney auth flow node identifier for this action |
| `actionId` | string |  | Whitney's identifier for this action invocation |
| `sentAt` | string (date-time) |  | RFC 3339 timestamp the webhook was sent at |
| `oauth` | `iam.v1.PostLoginActionOAuthContext` |  |  |
| `userContext` | `iam.v1.PostLoginActionUserContext` |  |  |
| `authenticationContext` | `iam.v1.PostLoginActionAuthenticationContext` | yes |  |
| `requestContext` | `iam.v1.PostLoginActionRequestContext` | yes |  |

## iam.v1.PostLoginActionRequestContext

Request metadata for the Whitney auth_flow.checkpoint event, carried through for future blocklist/status-check use

| Field | Type | Required | Description |
|---|---|---|---|
| `ipAddress` | string | yes | The IP address the login request originated from |
| `userAgent` | string |  | The User-Agent header from the login request |
| `requestId` | string |  | Whitney's request identifier for the login attempt |

## iam.v1.PostLoginActionResponse

The verdict UAS returns for a Whitney post-login action

| Field | Type | Required | Description |
|---|---|---|---|
| `action` | string enum: allow, deny |  | Whether the login should be allowed or denied |
| `id_token` | `iam.v1.PostLoginActionTokenClaims` |  |  |
| `access_token` | `iam.v1.PostLoginActionTokenClaims` |  |  |
| `reason` | string |  | The customer-facing message explaining why the login was denied. Present only when action is deny |

## iam.v1.PostLoginActionTokenClaims

Custom claims to attach to the id_token or access_token

| Field | Type | Required | Description |
|---|---|---|---|
| `custom_claims` | object |  | Map of custom claim name to value |

## iam.v1.PostLoginActionUser

The user who is logging in, as the full Users API object. Only userId is read by the webhook receiver

| Field | Type | Required | Description |
|---|---|---|---|
| `userId` | string |  | The Whitney (CIAM) identifier of the user |

## iam.v1.PostLoginActionUserContext

The user who is logging in. Null when no user resolved upstream

| Field | Type | Required | Description |
|---|---|---|---|
| `isFirstLogin` | boolean |  | Whether this is the user's first login |
| `user` | `iam.v1.PostLoginActionUser` |  |  |

## iam.v1.RequestToJoinOrg

| Field | Type | Required | Description |
|---|---|---|---|
| `notificationSid` | string |  |  |
| `userSid` | string (UserSid) |  | SID of the requesting user |
| `email` | string (email) |  | Email address of the requesting user |
| `firstName` | string |  | First name of the requesting user |
| `lastName` | string |  | Last name of the requesting user |
| `dateCreated` | string (date-time) |  | Date the join request was created |
| `scope` | string |  | The SID of the entity requested to join (OR…, AC…, etc) |
| `scopeType` | string enum: organization, account, subaccount, resource |  | Type of the scope entity for the requested role |
| `scopeName` | string |  | Scope Name e.g. Account or Organization friendly name |
| `roles` | array of object |  | The requested roles |
| `status` | string |  | Display status of the join request (e.g. Active, Expired), derived by the downstream service from the underlying notification's state and expiry. Does not map 1:1 to the notification's internal status. |

## iam.v1.RequestToJoinOrgRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `organizationSid` | string (OrganizationSid) | yes | Unique Twilio sid of the organization to request to join |
| `roleSids` | array of string (IamRoleSid) | yes | SIDs of the requested roles |

## iam.v1.RequestToJoinOrgResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `notificationSid` | string |  | SID of the created join-org request notification |

## iam.v1.RequestToJoinOrgSelf

| Field | Type | Required | Description |
|---|---|---|---|
| `notificationSid` | string |  |  |
| `scope` | string |  | The SID of the entity requested to join (OR…, AC…, etc) |
| `scopeType` | string enum: organization, account, subaccount, resource |  | Type of the scope entity for the requested role |
| `scopeName` | string |  | Scope Name e.g. Account or Organization friendly name |
| `roles` | array of object |  | The requested roles |
| `dateCreated` | string (date-time) |  | Date the join request was created |
| `expirationDate` | string (date-time) |  | Date the join request expires, if applicable |
| `status` | string |  | Display status of the join request (e.g. Active, Expired, Declined, Accepted), derived by the downstream service from the underlying notification's state and expiry. Does not map 1:1 to the notification's internal status. |

## iam.v1.SocialConnection

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | Social Connection Name (e.g. google, github etc) |
| `dateCreated` | string (date-time) |  | The creation date and time of the social connection |

## iam.v1.SubaccountBatch

| Field | Type | Required | Description |
|---|---|---|---|
| `batchId` | string | yes | The unique identifier for this batch operation, also used as the public Job ID. |
| `accountId` | string | yes | The ID of the parent account that owns this batch. |
| `workflowType` | `iam.v1.SubaccountBatchWorkflowType` | yes |  |
| `status` | `iam.v1.SubaccountBatchStatus` | yes |  |
| `actorUserId` | string | yes | The ID of the user who submitted the batch. |
| `actorUserEmail` | string |  | The email of the user who submitted the batch. |
| `totalCount` | integer (int32) |  | The total number of subaccounts in the batch. |
| `successCount` | integer (int32) |  | The number of subaccounts processed successfully. |
| `failureCount` | integer (int32) |  | The number of subaccounts that failed processing. |
| `dateCreated` | string (date-time) | yes | The date the batch was submitted, given in RFC 3339 format. |
| `dateUpdated` | string (date-time) | yes | The date the batch was last updated, given in RFC 3339 format. |
| `dateCompleted` | string (date-time) |  | The date the batch reached a terminal state, given in RFC 3339 format. |

## iam.v1.SubaccountBatchAccepted

| Field | Type | Required | Description |
|---|---|---|---|
| `batchId` | string | yes | The generated batch identifier, also used as the public Job ID. |

## iam.v1.SubaccountBatchStatus

Type: string enum: SCHEDULED, PROCESSING, COMPLETED, FAILED, CANCELLED

## iam.v1.SubaccountBatchWorkflowType

Type: string enum: BULK_SUBACCOUNT_SUSPEND, BULK_SUBACCOUNT_UNSUSPEND, BULK_SUBACCOUNT_CLOSE

## iam.v1.SubaccountCount

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer (int64) | yes | The number of active subaccounts of the authenticated account. |

## iam.v1.User

| Field | Type | Required | Description |
|---|---|---|---|
| `userSid` | string (UserSid) |  | Unique Twilio user sid |
| `firstName` | string |  | User first name |
| `lastName` | string |  | User last name |
| `email` | string (email) |  | User email address |
| `emailVerified` | boolean |  | Whether the user email is verified or not |
| `sso` | boolean |  | Whether the user has SSO enabled |
| `organizationSid` | string (OrganizationSid) |  | Unique Twilio organization sid |
| `organizationFriendlyName` | string |  | Organization friendly name |
| `currentAccountSid` | string (AccountSid) |  | Unique Twilio account sid |
| `timeZone` | string |  | User time zone |
| `socialConnections` | array of `iam.v1.SocialConnection` |  | List of social connections associated with the user |

## iam.v1.UserPatchRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `firstName` | string |  | User first name |
| `lastName` | string |  | User last name |
| `timeZone` | string |  | The user's timezone in IANA Time Zone Database format |

## iam.v1.UserPatchResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `userSid` | string (UserSid) |  | Unique Twilio user sid |
| `firstName` | string |  | User first name |
| `lastName` | string |  | User last name |
| `timeZone` | string |  | The user's timezone in IANA Time Zone Database format |

## iam.v1.account.ConnectApp

A Connect App owned by a Twilio account.

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string (ConnectAppSid) |  | The unique identifier of the Connect App. |
| `accountSid` | string (AccountSid) |  | The account that owns the Connect App. |
| `active` | boolean |  | Whether the Connect App is active. Inactive apps are never returned by the list endpoint. |
| `friendlyName` | string |  | The name shown to a user being asked to authorize the Connect App. |
| `companyName` | string |  | The name of the company that publishes the Connect App. |
| `description` | string |  | A description of what the Connect App does. |
| `homepageUrl` | string (uri) |  | The public homepage of the Connect App. |
| `authorizeRedirectUrl` | string (uri) |  | Where the user is sent after allowing or denying authorization. |
| `deauthorizeCallbackUrl` | string (uri) |  | The URL Twilio calls when an account deauthorizes the Connect App. |
| `deauthorizeCallbackMethod` | string enum: GET, POST |  | The HTTP method used for the deauthorize callback. |
| `imageUrl` | string |  | An internal storage reference for the app logo, as a relative path. It is not a browser-renderable URL; use presignedImageUrl to display the logo. |
| `presignedImageUrl` | string (uri) |  | A short-lived URL to download the app logo. Returned only when fetching a single Connect App, and only if the app has a logo. Do not cache it. |
| `tosUrl` | string (uri) |  | The terms of service for the Connect App. |
| `permissions` | array of string enum: get-all, post-all |  | The permissions the Connect App requests. |
| `dateCreated` | string (date-time) |  | When the Connect App was created. |
| `dateUpdated` | string (date-time) |  | When the Connect App was last updated. |

## iam.v1.account.ConnectAppAuthorizeRequest

The user's decision on the consent page. The authorizing account is always the authenticated account.

| Field | Type | Required | Description |
|---|---|---|---|
| `connectAppSid` | string (ConnectAppSid) | yes | The sid of the Connect App being authorized. |
| `response` | string enum: ALLOW, DENY |  | ALLOW grants the app access; DENY returns an error redirect and changes nothing. |

## iam.v1.account.ConnectAppAuthorizeResponse

Where to send the user next.

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) |  | On ALLOW, the authorizeRedirectUrl with AccountSid (the Connect subaccount) and state added. On DENY, the authorizeRedirectUrl with error=unauthorized_client and state added. |

## iam.v1.account.ConnectAppConsentView

What the authorize (consent) page shows for a Connect App, for the authenticated account.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | The Connect App's friendly name. |
| `company` | string |  | The company that owns the Connect App. |
| `description` | string |  | A description of the Connect App. |
| `permissions` | array of string enum: get-all, post-all |  | The permissions the Connect App asks for. |
| `presignedImageUrl` | string (uri) |  | A short-lived URL to download the app logo, or null if the app has no logo. Do not cache it. |
| `alreadyAuthorized` | boolean |  | Whether the authenticated account has already authorized this Connect App. |
| `redirectUrl` | string (uri) |  | Set only when alreadyAuthorized is true. The authorizeRedirectUrl with AccountSid (the Connect subaccount) and state added; redirect the user here instead of showing the consent page. |

## iam.v1.account.ConnectAppImageUploadUrl

A short-lived URL to upload a Connect App image to, and the key to pass on create or update.

| Field | Type | Required | Description |
|---|---|---|---|
| `presignedUrl` | string (uri) |  | Presigned S3 URL to upload the image to with a PUT. The request must send exactly contentType and the requested FileSize. Valid until expiresAt. |
| `imageKey` | string |  | The key of the uploaded image. Pass it as imageKey when creating or updating the Connect App. |
| `contentType` | string enum: image/png, image/jpeg, image/gif |  | The Content-Type the upload must be sent with. |
| `expiresAt` | string (date-time) |  | When presignedUrl stops accepting uploads (5 minutes after it is issued). |

## iam.v1.account.ConnectAppPage

A page of Connect Apps.

| Field | Type | Required | Description |
|---|---|---|---|
| `content` | array of `iam.v1.account.ConnectApp` | yes | The Connect Apps on this page. |
| `meta` | object |  |  |

## iam.v1.account.ConnectAppRequest

The body of a Connect App create or update. The owner is never taken from the body; it is the authenticated account.

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | string | yes | The name of the Connect App. |
| `companyName` | string | yes | The company that owns the Connect App. |
| `description` | string |  | A description of the Connect App. |
| `homepageUrl` | string (uri) | yes | The public homepage of the Connect App. |
| `authorizeRedirectUrl` | string (uri) | yes | Where the user is sent after authorizing the Connect App. |
| `deauthorizeCallbackUrl` | string (uri) |  | Called when an account deauthorizes the Connect App. |
| `deauthorizeCallbackMethod` | string enum: GET, POST |  | The HTTP method for deauthorizeCallbackUrl. Defaults to POST. |
| `tosUrl` | string (uri) |  | The Connect App's terms of service. |
| `permissions` | array of string enum: get-all, post-all | yes | The permissions the Connect App asks for. |
| `imageKey` | string |  | The imageKey from POST /v1/Account/ConnectApps/image/presigned-url, after the image was uploaded. Omit on update to keep the current image. |

## iam.v1.account.VendorOauthAppCreateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  |  |
| `friendly_name` | string |  |  |
| `owner_sid` | string |  |  |
| `description` | string |  |  |
| `client_sid` | string |  |  |
| `token_endpoint_auth_method` | string enum: client_secret_basic |  | Determines how the client authenticates. Account OAuth apps on v1 only support 'client_secret_basic'. For PKCE (none), use the v2 API. |
| `policy` | object |  |  |
| `access_token_ttl` | integer |  |  |

## iam.v1.account.VendorOauthAppCreateUpdateResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  |  |
| `sid` | string |  |  |
| `friendly_name` | string |  |  |
| `description` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `created_by` | string |  |  |
| `creator_sid` | string |  | The unique identifier (SID) of the user who created this OAuth app. |
| `secret` | string |  |  |
| `status` | string |  |  |
| `policy` | object |  |  |
| `access_token_ttl` | integer |  |  |

## iam.v1.account.VendorOauthAppUpdateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  |  |
| `friendly_name` | string |  |  |
| `description` | string |  |  |
| `policy` | object |  |  |
| `access_token_ttl` | integer |  |  |

## iam.v1.account.vendoroauthapp

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  |  |
| `sid` | string |  |  |
| `friendly_name` | string |  |  |
| `description` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `status` | string |  |  |
| `policy` | object |  |  |
| `created_by` | string |  |  |
| `creator_sid` | string |  | The unique identifier (SID) of the user who created this OAuth app. |
| `access_token_ttl` | integer |  |  |

## iam.v1.account_search_account

| Field | Type | Required | Description |
|---|---|---|---|
| `accountSid` | string |  |  |
| `accountPath` | string |  |  |
| `status` | integer |  |  |
| `dormant` | boolean |  |  |
| `trial` | boolean |  |  |
| `memberPlatform` | string |  |  |
| `friendlyName` | string |  |  |
| `subaccount` | boolean |  |  |

## iam.v1.account_search_list_meta

| Field | Type | Required | Description |
|---|---|---|---|
| `previousToken` | string |  |  |
| `nextToken` | string |  |  |
| `pageSize` | integer |  |  |
| `totalPages` | integer |  |  |
| `totalResults` | integer |  |  |

## iam.v1.account_search_request

| Field | Type | Required | Description |
|---|---|---|---|
| `searchString` | string |  |  |
| `parentAccountId` | string |  |  |
| `status` | array of integer |  |  |
| `dormant` | boolean |  |  |
| `trial` | boolean |  |  |
| `subaccount` | boolean |  |  |

## iam.v1.account_search_role_response

Type: array of object

## iam.v1.account_stats_response

| Field | Type | Required | Description |
|---|---|---|---|
| `numberOfAccounts` | integer |  |  |

## iam.v1.create-consent

| Field | Type | Required | Description |
|---|---|---|---|
| `csrf_token` | string | yes |  |
| `csrf_token_session_state` | string | yes |  |
| `redirect_uri` | string (uri) |  |  |
| `client_sid` | string | yes |  |
| `vendor_client_id` | string | yes |  |
| `response` | string enum: allow, deny | yes |  |
| `owner_sid` | string | yes |  |
| `actor_sid` | string | yes |  |
| `issuer` | string | yes |  |
| `allow` | array of string |  |  |

## iam.v1.get_keys

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Key resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `flags` | array of string |  |  |

## iam.v1.key

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Key resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the resource was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `policy` | object |  | The \`Policy\` object is a collection that specifies the allowed Twilio permissions for the restricted key. For more information on the permissions available with restricted API keys, refer to the [Twilio documentation](https://www.twilio.com/docs/iam/api-keys/restricted-api-keys#permissions-available-with-restricted-api-keys). |

## iam.v1.new_key

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that that we created to identify the NewKey resource. You will use this as the basic-auth `user` when authenticating to the API. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `date_created` | string (date-time-rfc-2822) |  | The date and time in GMT that the API Key was created specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `date_updated` | string (date-time-rfc-2822) |  | The date and time in GMT that the new API Key was last updated specified in [RFC 2822](https://www.ietf.org/rfc/rfc2822.txt) format. |
| `secret` | string |  | The secret your application uses to sign Access Tokens and to authenticate to the REST API (you will use this as the basic-auth `password`). **Note that for security reasons, this field is ONLY returned when the API Key is first created.** |
| `policy` | object |  | Collection of allow assertions. |

## iam.v1.organization.AgentAccountAccess

Which accounts a category's agents may reach.

| Field | Type | Required | Description |
|---|---|---|---|
| `mode` | string enum: ALL_ACCOUNTS, SPECIFIC_ACCOUNTS | yes |  |
| `accounts` | array of `iam.v1.organization.AgentAccountAccessAccount` | yes | The accounts, ordered by account_sid. Empty for ALL_ACCOUNTS. |

## iam.v1.organization.AgentAccountAccessAccount

An account a category's agents may reach.

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string | yes |  |
| `friendly_name` | string |  | The account's friendly name. Null when it could not be read. |
| `account_type` | string enum: ACCOUNT, SUBACCOUNT |  | Whether the account is a subaccount of another. The chosen accounts are main accounts, so this is ACCOUNT. Null when it could not be read. |
| `added_by` | string |  | The name of the user who added the account to the selection, looked up when the selection is read. Null for an account chosen before this was recorded, or when the name could not be looked up. |
| `added_by_sid` | string |  | The SID of the user who added the account to the selection. Null for an account chosen before this was recorded. An account that stays in the selection when it is saved again keeps its added_by_sid. |
| `date_added` | string (date-time) |  | When the account was added to the selection. Null for an account chosen before this was recorded. |

## iam.v1.organization.AgentAccountAccessRequest

Which accounts a category's agents may reach. The mode and the list must agree.

| Field | Type | Required | Description |
|---|---|---|---|
| `mode` | string enum: ALL_ACCOUNTS, SPECIFIC_ACCOUNTS | yes | ALL_ACCOUNTS, every account and subaccount of the organization, including ones created later. SPECIFIC_ACCOUNTS, only the accounts in accountSids and their subaccounts. A chosen account covers its subaccounts, so a subaccount is not listed. |
| `accountSids` | array of string |  | The main accounts, from 1 to 20. A subaccount is a 400, choose its parent. Replaces the saved list. Required and not empty for SPECIFIC_ACCOUNTS (to take the limit off, send ALL_ACCOUNTS), empty or absent for ALL_ACCOUNTS. |

## iam.v1.organization.AgentPermissionPart

One part of an organization's agent permissions.

| Field | Type | Required | Description |
|---|---|---|---|
| `mode` | string enum: ALL_READ, ALL_READ_WRITE, SPECIFIC | yes |  |
| `permissions` | array of string |  | The selected permissions, as /namespace/product/name/action, at most 2000. Required and not empty for SPECIFIC, empty or absent for the other modes. |

## iam.v1.organization.AgentPermissions

What any agent of the category may do in the organization. A part the category does not have is null, so CLI has organization and user null.

| Field | Type | Required | Description |
|---|---|---|---|
| `account` | `iam.v1.organization.AgentPermissionPart` | yes |  |
| `organization` | `iam.v1.organization.AgentPermissionPart` |  |  |
| `user` | `iam.v1.organization.AgentPermissionPart` |  |  |
| `pools` | object | yes | The permissions each context offers agents of the category, for rendering a selection. A context the category does not have is empty. |
| `account_access` | `iam.v1.organization.AgentAccountAccess` | yes |  |

## iam.v1.organization.AgentPermissionsRequest

The parts to change. A part left out keeps its setting, and at least one part is required, accountAccess counting as a part. A part the category does not have is a 400, so CLI takes account only, and accountAccess is allowed for CLI and MCP alike.

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: MCP, CLI |  | The CIMD category whose agent permissions to set. Defaults to MCP. |
| `account` | `iam.v1.organization.AgentPermissionPart` |  |  |
| `organization` | `iam.v1.organization.AgentPermissionPart` |  |  |
| `user` | `iam.v1.organization.AgentPermissionPart` |  |  |
| `accountAccess` | `iam.v1.organization.AgentAccountAccessRequest` |  |  |

## iam.v1.organization.AgentRegistrationRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `clientUrl` | string | yes | The agent's CIMD document URL, which is its client id. Must start with https:// and have a host and a path, with no credentials, fragment or dot segments. |
| `enabled` | boolean |  | Whether users in the organization can connect the agent. Defaults to false. |
| `type` | string enum: MCP, CLI |  | The CIMD category to register the agent for. A URL a category lists may be registered in that category only, and a URL no category lists only as MCP. Defaults to the category that lists the URL, else MCP. A URL is registered in one category per organization. |

## iam.v1.organization.AgentRegistrationUpdateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `enabled` | boolean | yes | Whether users in the organization can connect the agent. Disabling revokes every consent for the agent in the organization. |

## iam.v1.organization.GeneratePresignedImageUploadUrlResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `presigned_url` | string (uri) |  | Presigned S3 URL for uploading the image (PUT request). Valid for 5 minutes. |
| `image_key` | string |  | S3 key where the image will be stored. |
| `expires_at` | string (date-time) |  | Timestamp when the presigned URL expires |

## iam.v1.organization.KnownAgentClient

An agent the service knows, which an admin can register by its URL.

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | The agent's name. The client_name its CIMD document publishes, read when the service started, else the name the domain of its URL gives. |
| `url` | string (uri) | yes | The agent's CIMD document URL, to send as clientUrl when registering it. |
| `registered` | boolean | yes | True when the caller's organization has a registration for the URL, enabled or disabled. |

## iam.v1.organization.KnownAgentClients

The agents each CIMD category knows.

| Field | Type | Required | Description |
|---|---|---|---|
| `known_clients` | object | yes | The known agents by CIMD category, MCP and CLI. Every configured category is present, with an empty list when it knows none. Agents are in the order the service lists them. |

## iam.v1.organization.VendorOauthAppCreateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  |  |
| `friendly_name` | string |  |  |
| `owner_sid` | string |  |  |
| `description` | string |  |  |
| `client_sid` | string |  |  |
| `token_endpoint_auth_method` | string enum: client_secret_basic |  | Determines how the client authenticates. Organization OAuth apps only support 'client_secret_basic'. |
| `policy` | object |  |  |
| `image_url` | string (uri) |  |  |
| `image_key` | string |  |  |
| `company_name` | string |  |  |
| `homepage_url` | string (uri) |  |  |
| `tos_url` | string (uri) |  |  |
| `redirect_urls` | array of string (uri) |  |  |
| `access_token_ttl` | integer |  |  |

## iam.v1.organization.VendorOauthAppCreateUpdateResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  |  |
| `sid` | string |  |  |
| `friendly_name` | string |  |  |
| `description` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `created_by` | string |  |  |
| `creator_sid` | string |  | The unique identifier (SID) of the user who created this OAuth app. |
| `secret` | string |  | Client secret. Only present for confidential apps (token_endpoint_auth_method=client_secret_basic) and only returned at creation time. |
| `token_endpoint_auth_method` | string enum: client_secret_basic |  |  |
| `status` | string |  |  |
| `policy` | object |  |  |
| `authorization_url` | string (uri) |  |  |
| `image_url` | string (uri) |  |  |
| `company_name` | string |  |  |
| `homepage_url` | string (uri) |  |  |
| `tos_url` | string (uri) |  |  |
| `redirect_urls` | array of string (uri) |  |  |
| `access_token_ttl` | integer |  |  |

## iam.v1.organization.VendorOauthAppUpdateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string |  |  |
| `description` | string |  |  |
| `token_endpoint_auth_method` | string enum: client_secret_basic |  | Determines how the client authenticates. Organization OAuth apps only support 'client_secret_basic'. |
| `policy` | object |  |  |
| `company_name` | string |  |  |
| `homepage_url` | string (uri) |  |  |
| `tos_url` | string (uri) |  |  |
| `redirect_urls` | array of string (uri) |  |  |
| `image_url` | string (uri) |  |  |
| `image_key` | string |  |  |
| `access_token_ttl` | integer |  |  |

## iam.v1.organization.agentregistration

A CIMD client, an MCP agent or the Twilio CLI, that an organization has registered.

| Field | Type | Required | Description |
|---|---|---|---|
| `registration_sid` | string | yes | The agent's identity in the organization. |
| `friendly_name` | string |  | The agent's name, from its CIMD document. Null when there is none, and then the screens show the CIMD URL. It cannot be set or changed. |
| `client_url` | string | yes | The agent's CIMD document URL, as registered. |
| `origin` | string | yes | The host of the CIMD document URL. |
| `enabled` | boolean | yes | Whether users in the organization can connect the agent. |
| `cimd_category` | string |  | The CIMD category the agent is registered for, MCP or CLI. MCP for one registered before categories existed. |
| `created_by` | string |  | The name of the user who registered the agent, looked up when the registration is read. Null when the registration was made before the user was recorded, or the name could not be looked up. A user who has since been deleted shows as (Deleted User). |
| `created_by_sid` | string |  | The sid of the user who registered the agent. Null when the registration was made before the user was recorded. |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |

## iam.v1.organization.vendoroauthapp

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string |  |  |
| `sid` | string |  |  |
| `friendly_name` | string |  |  |
| `description` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `status` | string |  |  |
| `policy` | object |  |  |
| `created_by` | string |  |  |
| `creator_sid` | string |  | The unique identifier (SID) of the user who created this OAuth app. |
| `token_endpoint_auth_method` | string enum: client_secret_basic |  | Determines how the client authenticates. Organization OAuth apps only support 'client_secret_basic'. |
| `company_name` | string |  |  |
| `homepage_url` | string (uri) |  |  |
| `tos_url` | string (uri) |  |  |
| `redirect_urls` | array of string (uri) |  |  |
| `image_url` | string (uri) |  |  |
| `presigned_image_url` | string (uri) |  | Presigned URL for temporary direct access to the image. Valid for 5 minutes. |
| `presigned_image_url_expires_at` | string (date-time) |  | Timestamp when the presigned image URL expires |
| `authorization_url` | string (uri) |  |  |
| `access_token_ttl` | integer |  |  |

## iam.v1.role_permission

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that identifies the Permission resource. |
| `namespace` | string |  | The namespace of the permission (e.g., twilio). |
| `product` | string |  | The product the permission belongs to (e.g., iam). |
| `resource` | string |  | The resource the permission applies to (e.g., roles). |
| `action` | string |  | The action granted by the permission (e.g., read). |
| `externalDescription` | string |  | The external description of the permission. |

## oauth.v1.token

| Field | Type | Required | Description |
|---|---|---|---|
| `access_token` | string |  | Token which carries the necessary information to access a Twilio resource directly. |
| `refresh_token` | string |  | Token which carries the information necessary to get a new access token. |
| `id_token` | string |  | Token which carries the information necessary of user profile. |
| `token_type` | string |  | Token type |
| `expires_in` | integer (int64) |  |  |

## role_enum_scope_type

Type: string enum: ORGANIZATION, ACCOUNT, SUB_ACCOUNT, RESOURCE

