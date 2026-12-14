#!/usr/bin/env python3
"""Publish a text post or blog article share to LinkedIn using `keys get LINKEDIN_AUTH`."""

import argparse
import json
import mimetypes
import os
import subprocess
import sys
import urllib.error
import urllib.request


def get_token() -> str:
    env_token = os.environ.get("LINKEDIN_AUTH", "").strip()
    if env_token:
        return env_token
    return subprocess.check_output(["keys", "get", "LINKEDIN_AUTH"], text=True).strip()


def get_person_urn(token: str) -> str:
    req = urllib.request.Request(
        "https://api.linkedin.com/v2/userinfo",
        headers={"Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode())
    sub = data.get("sub")
    if not sub:
        raise RuntimeError("Could not determine LinkedIn person sub from /v2/userinfo")
    return f"urn:li:person:{sub}"


def upload_image(token: str, author: str, image_path: str) -> str:
    register_payload = {
        "registerUploadRequest": {
            "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"],
            "owner": author,
            "serviceRelationships": [
                {
                    "relationshipType": "OWNER",
                    "identifier": "urn:li:userGeneratedContent",
                }
            ],
        }
    }
    req = urllib.request.Request(
        "https://api.linkedin.com/v2/assets?action=registerUpload",
        data=json.dumps(register_payload).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        reg = json.loads(resp.read().decode())

    upload_url = reg["value"]["uploadMechanism"][
        "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"
    ]["uploadUrl"]
    asset_urn = reg["value"]["asset"]

    mime_type, _ = mimetypes.guess_type(image_path)
    with open(image_path, "rb") as f:
        img_bytes = f.read()

    put_req = urllib.request.Request(
        upload_url,
        data=img_bytes,
        method="PUT",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": mime_type or "image/jpeg",
        },
    )
    with urllib.request.urlopen(put_req, timeout=30) as put_resp:
        if put_resp.status not in (200, 201):
            raise RuntimeError(f"Image upload failed with status {put_resp.status}")

    return asset_urn


def create_post(
    text: str,
    url: str | None = None,
    title: str | None = None,
    description: str | None = None,
    image_path: str | None = None,
) -> tuple[int, str | None]:
    token = get_token()
    author = get_person_urn(token)

    media_category = "NONE"
    media_list = None
    if image_path:
        asset_urn = upload_image(token, author, image_path)
        media_category = "IMAGE"
        media_list = [{"status": "READY", "media": asset_urn}]
    elif url:
        media_category = "ARTICLE"
        media_item: dict = {"status": "READY", "originalUrl": url}
        if title:
            media_item["title"] = {"text": title}
        if description:
            media_item["description"] = {"text": description}
        media_list = [media_item]

    payload: dict = {
        "author": author,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": text},
                "shareMediaCategory": media_category,
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"},
    }
    if media_list:
        payload["specificContent"]["com.linkedin.ugc.ShareContent"]["media"] = media_list

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        "https://api.linkedin.com/v2/ugcPosts",
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            post_id = resp.headers.get("x-restli-id")
            return resp.status, post_id
    except urllib.error.HTTPError as err:
        detail = err.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"LinkedIn API error {err.code}: {detail}") from err


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish a post to your personal LinkedIn feed.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="Post commentary text")
    group.add_argument("--file", help="Path to a text file containing the post commentary")
    parser.add_argument("--image", help="Optional local image path to upload and attach")
    parser.add_argument("--url", help="Optional article URL to attach as a link card")
    parser.add_argument("--title", help="Optional article title override")
    parser.add_argument("--description", help="Optional article description override")
    args = parser.parse_args()

    text = args.text
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read().strip()

    status, post_id = create_post(
        text=text,
        url=args.url,
        title=args.title,
        description=args.description,
        image_path=args.image,
    )
    print(f"Published! HTTP {status} | Post URN: {post_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
