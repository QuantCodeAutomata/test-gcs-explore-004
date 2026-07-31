"""List top-level prefixes and files in gs://lcm-data-lime-fintech."""

import os
import sys

from google.cloud import storage

BUCKET_NAME = os.environ.get("GCS_BUCKET", "lcm-data-lime-fintech")


def list_top_level(bucket_name: str) -> tuple[list, list]:
    """Return (files, subfolders) at the top level of the bucket."""
    client = storage.Client()
    iterator = client.list_blobs(bucket_name, prefix="", delimiter="/")
    files = list(iterator)           # consume iterator to populate prefixes
    subfolders = sorted(iterator.prefixes)
    return files, subfolders


def main() -> None:
    print(f"Bucket: gs://{BUCKET_NAME}")
    print("-" * 60)

    files, subfolders = list_top_level(BUCKET_NAME)

    print("Top-level subfolders (prefixes):")
    if subfolders:
        for prefix in subfolders:
            print(f"  {prefix}")
    else:
        print("  (none)")

    print("\nTop-level files (objects):")
    if files:
        for blob in files:
            print(f"  {blob.name}  ({blob.size} bytes, updated {blob.updated})")
    else:
        print("  (none)")

    print("-" * 60)
    print(f"Total: {len(subfolders)} subfolder(s), {len(files)} top-level file(s)")
    print("GCS_TEST_OK")


if __name__ == "__main__":
    main()
