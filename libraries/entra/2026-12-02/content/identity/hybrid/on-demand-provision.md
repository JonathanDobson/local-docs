---
title: 'On-demand provisioning using cloud sync'
description: This article describes how to use on-demand provisioning with Microsoft Entra Cloud Sync.
ms.topic: how-to
ms.tgt_pltfrm: na
ms.date: 04/09/2025
ms.subservice: hybrid
---

# On-demand provisioning using cloud sync

You can use cloud sync to test configuration changes by applying these changes to a single user. This on-demand provisioning helps you validate and verify that the changes made to the configuration were applied properly and are being correctly synchronized to Microsoft Entra ID.  This feature is only available in cloud sync and not Microsoft Entra Connect.

## Steps to use on-demand provisioning
To use on-demand provisioning, follow these steps:

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com) as at least a [Hybrid Identity Administrator](~/identity/role-based-access-control/permissions-reference.md#hybrid-identity-administrator).

1. Browse to **Entra ID** > **Entra Connect** > **Cloud sync**.

   :::image type="content" source="media/cloud-sync-sign-in/cloud-sync-configurations.png" alt-text="Screenshot that shows the Microsoft Entra Connect Cloud Sync home page." lightbox="media/cloud-sync-sign-in/cloud-sync-configurations.png":::
 4. Under **Configuration**, select your configuration.
 5. On the left, select **Provision on demand**.
 6. Enter the distinguished name of a user and select the **Provision** button.
 7. Once the process completes, a success screen appears with four green check marks. Any errors appear on the left side of the screen.

## Next steps

For more information, see [on-demand provisioning in cloud sync](cloud-sync/how-to-on-demand-provision.md)
