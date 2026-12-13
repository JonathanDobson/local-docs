---
title: View service principal for a managed identity
description: Step-by-step instructions for viewing the service principal of a managed identity.
ms.topic: how-to
ms.tgt_pltfrm: na
ms.date: 03/14/2025
ms.custom: devx-track-azurecli, devx-track-azurepowershell
appliesto:
zone_pivot_groups: identity-mi-service-principals
---

# View the service principal of a managed identity

Managed identities for Azure resources provide Azure services with an automatically managed identity in Microsoft Entra ID. You can use this identity to authenticate to any service that supports Microsoft Entra authentication without having credentials in your code. 

In this article, you'll learn how to view the service principal of a managed identity.

> [!NOTE] 
> Service principals are enterprise applications. 

## Prerequisites

- If you're unfamiliar with managed identities for Azure resources, see [What are managed identities for Azure resources?](~/identity/managed-identities-azure-resources/overview.md).
- If you don't already have an Azure account, [sign up for a free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before continuing.
- Enable [system assigned identity on a virtual machine](~/identity/managed-identities-azure-resources/qs-configure-portal-windows-vm.md#system-assigned-managed-identity) or [application](/azure/app-service/overview-managed-identity#add-a-system-assigned-identity).

::: zone pivot="identity-mi-service-principal-portal"
<!-- zone pivots doesn't support YML files -->

## View the service principal for a managed identity using the Azure portal
    
1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com/).
1. Browse to **Entra ID** > **Enterprise apps**.
1. In the **Manage** section select **All applications**.
1. Set a filter for "Application type == Managed Identities" and select **Apply**.
1. (Optional) In the search filter box, enter the name of the Azure resource that has system managed identities enabled or the name of the user assigned managed identity.

   :::image type="content" border="true" source="../media/how-to-view-managed-identity-service-principal-portal/view-managed-identity-service-principal-portal.png" alt-text="Screenshot of the View managed identity service principal."  lightbox="../media/how-to-view-managed-identity-service-principal-portal/view-managed-identity-service-principal-portal.png":::

## Next steps

For more information about managed identities, see [Managed identities for Azure resources](~/identity/managed-identities-azure-resources/overview.md).
::: zone-end

::: zone pivot="identity-mi-service-principal-cli"
## View the service principal of a managed identity using Azure CLI

[!INCLUDE [azure-cli-prepare-your-environment-no-header.md](~/../docs/reusable-content/azure-cli/azure-cli-prepare-your-environment-no-header.md)]

The following command demonstrates how to view the service principal of a virtual machine (VM) or application with managed identity enabled. Replace `<Azure resource name>` with your own values.

```azurecli-interactive
az ad sp list --display-name <Azure resource name>
```

## Next steps

For more information on managing Microsoft Entra service principals, see [Azure CLI ad sp](/cli/azure/ad/sp).
::: zone-end

::: zone pivot="identity-mi-service-principal-powershell"
## View the service principal for a managed identity using PowerShell

To run the scripts for this example, you have two options:
- Use the [Azure Cloud Shell](/azure/cloud-shell/overview), which you can open using the **Try It** button on the top right corner of code blocks.
- Run scripts locally by installing the latest version of [Azure PowerShell](/powershell/azure/install-azure-powershell), then sign in to Azure using `Connect-AzAccount`.
 
The following command demonstrates how to view the service principal of a virtual machine (VM) or application with *system assigned identity* enabled. Replace `<Azure resource name>` with your own values.

```powershell
Get-AzADServicePrincipal -DisplayName <Azure resource name>
```

## Next steps

For more information on viewing Microsoft Entra service principals using PowerShell, see [Get-AzADServicePrincipal](/powershell/module/az.resources/get-azadserviceprincipal).
::: zone-end
 
