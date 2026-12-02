---
title: Configure CheckProof for automatic user provisioning with Microsoft Entra ID
description: Learn how to automatically provision and de-provision user accounts from Microsoft Entra ID to CheckProof.



ms.topic: how-to
ms.date: 03/31/2026

# Customer intent: As an IT administrator, I want to learn how to automatically provision and deprovision user accounts from Microsoft Entra ID to CheckProof so that I can streamline the user management process and ensure that users have the appropriate access to CheckProof.
--- 

# Configure CheckProof for automatic user provisioning with Microsoft Entra ID

This article describes the steps you need to perform in both CheckProof and Microsoft Entra ID to configure automatic user provisioning. When configured, Microsoft Entra ID automatically provisions and de-provisions users and groups to [CheckProof](https://checkproof.com) using the Microsoft Entra provisioning service. For important details on what this service does, how it works, and frequently asked questions, see [Automate user provisioning and deprovisioning to SaaS applications with Microsoft Entra ID](~/identity/app-provisioning/user-provisioning.md). 


## Capabilities Supported
> [!div class="checklist"]
> * Create users in CheckProof
> * Remove users in CheckProof when they don't require access anymore
> * Keep user attributes synchronized between Microsoft Entra ID and CheckProof
> * Provision groups and group memberships in CheckProof
> * [Single sign-on](./checkproof-tutorial.md) to CheckProof (recommended)
> * Long lived bearer token authentication supported.

## Prerequisites

The scenario outlined in this article assumes that you already have the following prerequisites:

---
ms.date: 02/24/2025
ms.topic: include
# Purpose:
# This is used to include the content for prerequisites in SaaS apps articles
--- 

- A Microsoft Entra user account with an active subscription. If you don't already have one, you can [Create an account for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- One of the following roles: 
    - [Application Administrator](/entra/identity/role-based-access-control/permissions-reference#application-administrator)
    - [Cloud Application Administrator](/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)
    - [Application Owner](/entra/fundamentals/users-default-permissions#owned-enterprise-applications).
* A CheckProof account with **SCIM Provisioning** function enabled.

## Step 1: Plan your provisioning deployment
1. Learn about [how the provisioning service works](~/identity/app-provisioning/user-provisioning.md).
2. Determine who's in [scope for provisioning](~/identity/app-provisioning/define-conditional-rules-for-provisioning-user-accounts.md).
3. Determine what data to [map between Microsoft Entra ID and CheckProof](~/identity/app-provisioning/customize-application-attributes.md). 

<a name='step-2-configure-checkproof-to-support-provisioning-with-azure-ad'></a>

## Step 2: Configure CheckProof to support provisioning with Microsoft Entra ID

1. Log in to [CheckProof admin account](https://admin.checkproof.com/login).

2. Navigate to **Settings** > **Company Settings**.

	![Screenshot of provision.](media/checkproof-provisioning-tutorial/settings.png)

3. Select the **PROVISIONING** tab.

4. The **Provisioning URL** and **Provisioning Secret Token** is displayed. These values are entered in the **Tenant URL** and **Secret Token** field in the Provisioning tab of your CheckProof application.

	![Screenshot of tenant.](media/checkproof-provisioning-tutorial/token.png)

<a name='step-3-add-checkproof-from-the-azure-ad-application-gallery'></a>

## Step 3: Add CheckProof from the Microsoft Entra application gallery

Add CheckProof from the Microsoft Entra application gallery to start managing provisioning to CheckProof. If you have previously setup CheckProof for SSO, you can use the same application. However, we recommend that you create a separate app when testing out the integration initially. Learn more about adding an application from the gallery [here](~/identity/enterprise-apps/add-application-portal.md). 

## Step 4: Define who is in scope for provisioning 

---
ms.date: 02/24/2025
ms.topic: include
# Purpose:
# This is used to include the content for creating and assigning a user to application into in SaaS apps provisioning articles
--- 

The Microsoft Entra provisioning service allows you to scope who is provisioned based on assignment to the application, or based on attributes of the user or group. If you choose to scope who is provisioned to your app based on assignment, you can use the [steps to assign users and groups to the application](~/identity/enterprise-apps/assign-user-or-group-access-portal.md). If you choose to scope who is provisioned based solely on attributes of the user or group, you can [use a scoping filter](~/identity/app-provisioning/define-conditional-rules-for-provisioning-user-accounts.md). 

- Start small. Test with a small set of users and groups before rolling out to everyone. When scope for provisioning is set to assigned users and groups, you can control this by assigning one or two users or groups to the app. When scope is set to all users and groups, you can specify an [attribute based scoping filter](~/identity/app-provisioning/define-conditional-rules-for-provisioning-user-accounts.md). 

- If you need extra roles, you can [update the application manifest](~/identity-platform/howto-add-app-roles-in-apps.md) to add new roles.

## Step 5: Configure automatic user provisioning to CheckProof 

This section guides you through the steps to configure the Microsoft Entra provisioning service to create, update, and disable users and/or groups in CheckProof based on user and/or group assignments in Microsoft Entra ID.

<a name='to-configure-automatic-user-provisioning-for-checkproof-in-azure-ad'></a>

### To configure automatic user provisioning for CheckProof in Microsoft Entra ID:

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com) as at least a [Cloud Application Administrator](~/identity/role-based-access-control/permissions-reference.md#cloud-application-administrator).
1. Browse to **Entra ID** > **Enterprise apps**

	![Screenshot of Enterprise applications blade.](common/enterprise-applications.png)

1. In the applications list, select **CheckProof**.

	![Screenshot of the CheckProof link in the Applications list.](common/all-applications.png)

1. Select the **Provisioning** tab.

	![Screenshot of the Provisioning tab.](common/provisioning.png)

1. Select **+ New configuration**.

	![Screenshot of Provisioning tab automatic.](common/application-provisioning.png)

1. In the **Tenant URL** field, input your CheckProof Tenant URL and Secret Token. Select **Test Connection** to ensure Microsoft Entra ID can connect to CheckProof. If the connection fails, ensure your CheckProof account has the required admin permissions and try again.

	![Screenshot of Provisioning test connection.](common/provisioning-test-connection.png)

1. Select **Create** to create your configuration.

1. Select **Properties** on the **Overview** page.

1. In the **Notification Email** field, enter the email address of a person who should receive the provisioning error notifications and select the **Send an email notification when a failure occurs** check box.

	![Screenshot of Provisioning properties.](common/provisioning-properties.png)

1. Select **Attribute Mapping** in the left panel and select **users**.

1. Review the user attributes that are synchronized from Microsoft Entra ID to CheckProof in the **Attribute-Mapping** section. The attributes selected as **Matching** properties are used to match the user accounts in CheckProof for update operations. If you choose to change the [matching target attribute](~/identity/app-provisioning/customize-application-attributes.md), you need to ensure that the CheckProof API supports filtering users based on that attribute. Select the **Save** button to commit any changes.

   |Attribute|Type|Supported For Filtering|
   |---|---|--|
   |userName|String|&check;|
   |active|Boolean||
   |roles|String||
   |displayName|String||
   |emails[type eq "work"].value|String||
   |preferredLanguage|String||
   |name.givenName|String||
   |name.familyName|String||
   |phoneNumbers[type eq "mobile"].value|String||
   |externalId|String||

1. Review the group attributes that are synchronized from Microsoft Entra ID to CheckProof in the **Attribute-Mapping** section. The attributes selected as **Matching** properties are used to match the groups in CheckProof for update operations. Select the **Save** button to commit any changes.

      |Attribute|Type|Supported For Filtering|
      |---|---|--|
      |displayName|String|&check;|
      |externalId|String||
      |members|Reference||

1. To configure scoping filters, refer to the instructions provided in the [Scoping filter article](~/identity/app-provisioning/define-conditional-rules-for-provisioning-user-accounts.md).

1. Use [on-demand provisioning](~/identity/app-provisioning/provision-on-demand.md) to validate sync with a small number of users before deploying more broadly in your organization.

1. When you're ready to provision, select **Start Provisioning** from the **Overview** page.

## Step 6: Monitor your deployment

---
ms.date: 02/24/2025
ms.topic: include
# Purpose:
# This is used to include the content for monitoring deployment of an application in SaaS apps provisioning articles
--- 

Once you configure provisioning, use the following resources to monitor your deployment:

1. Use the [provisioning logs](~/identity/monitoring-health/concept-provisioning-logs.md) to determine which users are provisioned successfully or unsuccessfully
2. Check the [progress bar](~/identity/app-provisioning/application-provisioning-when-will-provisioning-finish-specific-user.md) to see the status of the provisioning cycle and how close it's to completion
3. If the provisioning configuration seems to be in an unhealthy state, the application goes into quarantine. Learn more about quarantine states the [application provisioning quarantine status](~/identity/app-provisioning/application-provisioning-quarantine-status.md) article.

## Additional resources

* [Managing user account provisioning for Enterprise Apps](~/identity/app-provisioning/configure-automatic-user-provisioning-portal.md)
* [What is application access and single sign-on with Microsoft Entra ID?](~/identity/enterprise-apps/what-is-single-sign-on.md)

## Related content

* [Learn how to review logs and get reports on provisioning activity](~/identity/app-provisioning/check-status-user-account-provisioning.md)
