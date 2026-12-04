# Terraform AWS Provider 6.74.0 — overview

HashiCorp's **Terraform AWS provider**, release **v6.74.0** (2026-11-23), the newest release
when ingested. The docs are the Markdown the Terraform Registry renders, taken from
`website/docs` at the release tag (commit `37a03ed2`), plus the 6.x changelog. The last 5.x
release (5.100.0) is a separate set beside this one.

## Layout

| Folder | What it holds |
|---|---|
| `content/r/<name>.html.markdown` | **Resources**: `r/s3_bucket.html.markdown` documents `aws_s3_bucket`: Example Usage, Argument Reference, Attribute Reference, Timeouts, Import |
| `content/d/<name>.html.markdown` | **Data sources**: `d/iam_policy_document.html.markdown` documents `data "aws_iam_policy_document"` |
| `content/list-resources/` | **List resources** (new in 6.x): `list "aws_s3_bucket" "example" {}` blocks that list existing resources of a type |
| `content/actions/` | **Actions** (new in 6.x): imperative operations such as `aws_lambda_invoke`, `aws_cloudfront_create_invalidation`, `aws_sns_publish`, `aws_ec2_stop_instance` |
| `content/ephemeral-resources/` | Values never stored in state: `secretsmanager_secret_version`, `ssm_parameter`, `lambda_invocation`… |
| `content/functions/` | Provider functions: `arn_build`, `arn_parse`, `trim_iam_role_path`, `user_agent` |
| `content/guides/` | `version-6-upgrade` (and 2–5), `enhanced-region-support`, `resource-tagging`, `tag-policy-compliance`, `custom-service-endpoints`, `continuous-validation-examples`, `using-aws-with-awscc-provider` |
| `content/index.html.markdown` | Provider configuration: authentication, `region`, `assume_role`, `default_tags`, `ignore_tags`, every provider argument |
| `content/release-notes/CHANGELOG-6.x.md` | Every release 6.0.0–6.74.0, newest first |

Each page's front matter has `subcategory` (the AWS service, e.g. "S3 (Simple Storage)") and `page_title` ("AWS: aws_s3_bucket").

## Where to look for…

- **A resource's arguments and attributes**: `r/<name without aws_>.html.markdown` (`r/lambda_function`, `r/elasticache_replication_group`, `r/cloudfront_distribution`, `r/lb_listener`).
- **Upgrading from 5.x**: `guides/version-6-upgrade.html.markdown` (removed arguments, nullable-boolean validation, per-resource changes).
- **The new `region` argument on resources**: `guides/enhanced-region-support.html.markdown`.
- **When a resource, argument or value appeared**: `release-notes/CHANGELOG-6.x.md` (BREAKING CHANGES, NOTES, FEATURES, ENHANCEMENTS, BUG FIXES per release).
- **Import an existing resource**: the "Import" section at the end of each resource page.
- **Provider authentication, regions, assume role**: `index.html.markdown`.
- **Tags on every resource**: `guides/resource-tagging.html.markdown`; organisation tag policies: `guides/tag-policy-compliance.html.markdown`.
- **Reading a secret without storing it in state**: `ephemeral-resources/secretsmanager_secret_version.html.markdown`.
- **Running an operation from Terraform (invoke a Lambda, invalidate CloudFront)**: `actions/`.

## Version notes

- **6.0.0** (2025-06-18, `guides/version-6-upgrade.html.markdown`): adds `region` to most resources; removes OpsWorks Stacks, SimpleDB and WorkLink support; nullable booleans (e.g. ElastiCache `at_rest_encryption_enabled`) accept only `true`, `false` or `""`; `aws_eip` loses `vpc` (use `domain`); `aws_flow_log` loses `log_group_name`; `aws_elasticache_replication_group.auth_token_update_strategy` no longer has a default; `aws_s3_bucket` and `data.aws_s3_bucket` use `bucket_region`; `data.aws_region` deprecates `name`.
- **6.21.0**: `aws_lambda_function` accepts `nodejs24.x`, `java25` and `python3.14`.
- **6.42.0**: CDKTF documentation removed from the provider.
- 6.x adds list resources and actions (folders above).

## Search tips

- File names drop the `aws_` prefix: `aws_iam_role` → `r/iam_role.html.markdown`.
- Sections are always "Example Usage", "Argument Reference", "Attribute Reference", "Import"; arguments are listed as `` * `name` - (Required|Optional) … ``.
- Search by the AWS service's subcategory name ("S3 (Simple Storage)", "Lambda") to find all its resources.
- Valid enum values (Lambda runtimes and the like) often aren't listed in the docs: pages link to the AWS API reference, and the provider checks values against the AWS SDK for Go it is built with.
