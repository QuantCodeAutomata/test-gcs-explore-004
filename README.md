# test-gcs-explore-004

Lists top-level prefixes and files inside `gs://lcm-data-lime-fintech`
using the `google-cloud-storage` Python client with Application Default Credentials.

## Usage

```bash
python list_bucket.py
```

On success the script prints discovered top-level subfolders and files and
ends with the line `GCS_TEST_OK`.

## Auth configuration

The script reads two environment variables (populated by the container's
`main.py → setup_gcs_credentials()`):

| Variable | Purpose |
|---|---|
| `GOOGLE_APPLICATION_CREDENTIALS` | Path to the service-account JSON key file |
| `GCS_BUCKET` | Bucket name (default: `lcm-data-lime-fintech`) |

No credentials argument is passed to `storage.Client()`; ADC resolves
automatically.

## Known issue — truncated private key

The service-account key currently stored in `GCS_SERVICE_ACCOUNT_JSON` /
`/tmp/gcs-credentials/service-account.json` is **truncated**: the PEM body
contains 1085 bytes of DER data but a valid RSA 2048 PKCS#8 key requires
≥1217 bytes. The ASN.1 parser reports:

```
ASN.1 parsing error: short data (needed at least 132 additional bytes)
```

This causes `google.auth.exceptions.DefaultCredentialsError` at client
construction time. The fix requires regenerating the service-account key in
GCP IAM and re-injecting the complete JSON into the `GCS_SERVICE_ACCOUNT_JSON`
secret — no code change can reconstruct the missing key material.

## Dependencies

```
google-cloud-storage
```
