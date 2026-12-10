"""Check the catalog format accepted by GateCar and optional public commit references."""
import argparse
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value, maximum, label, required=True):
    require(isinstance(value, str) and len(value) <= maximum
            and (not required or bool(value.strip())), label + " 无效")


def matches(value, pattern):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def validate(data):
    require(isinstance(data, dict) and data.get("schema") == "gatecar.market.v1", "schema 无效")
    text(data.get("title"), 80, "title")
    plugins = data.get("plugins")
    require(isinstance(plugins, list) and len(plugins) <= 100, "plugins 须为最多100项的数组")
    identifiers = set()
    references = set()
    for plugin in plugins:
        require(isinstance(plugin, dict), "插件条目须为对象")
        identifier = plugin.get("id")
        require(matches(identifier, r"[a-z][a-z0-9-]{2,47}"), "插件 id 无效")
        require(identifier not in identifiers, "重复插件 id " + identifier)
        identifiers.add(identifier)
        text(plugin.get("name"), 60, identifier + " name")
        require(plugin.get("kind") in ("map", "track", "code"), identifier + " kind 无效")
        for field, limit in (("description", 2000), ("author", 100), ("category", 40)):
            text(plugin.get(field, ""), limit, identifier + " " + field, required=False)
        engines = plugin.get("engines", [])
        require(isinstance(engines, list) and all(matches(e, r"[a-z][a-z0-9_.-]{0,95}") for e in engines),
                identifier + " engines 无效")
        versions = plugin.get("versions")
        require(isinstance(versions, list) and 1 <= len(versions) <= 20, identifier + " versions 无效")
        seen = set()
        for version in versions:
            require(isinstance(version, dict), identifier + " 版本须为对象")
            tag = version.get("version")
            require(matches(tag, r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
                    and len(tag) <= 30 and tag not in seen, identifier + " 版本格式无效或重复")
            seen.add(tag)
            commit = version.get("commit")
            require(matches(commit, r"[0-9a-f]{40}"), identifier + " 须使用完整提交 SHA")
            url = version.get("github_url")
            require(matches(url, r"https://github\.com/[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_.-]{1,100}"),
                    identifier + " 须使用 GitHub 公开仓库首页")
            repo = url.removeprefix("https://github.com/").removesuffix(".git")
            require(repo.split("/")[1] not in (".", ".."), identifier + " 仓库名无效")
            spec = version.get("requires_host", ">=1.0")
            require(matches(spec, r"\s*(>=|<=|==|>|<)?\s*\d+(\.\d+)*\s*"), identifier + " requires_host 无效")
            references.add((repo, commit))
    return references


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def check_commits(references):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "GateCar-plugin-index"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    opener = build_opener(NoRedirect())

    def read(path):
        with opener.open(Request("https://api.github.com/repos/" + path, headers=headers), timeout=20) as response:
            return json.load(response)

    for repo, commit in sorted(references):
        try:
            metadata = read(repo)
            require(metadata.get("private") is False, repo + " 须为公开仓库")
            resolved = read(repo + "/commits/" + commit)
            require(resolved.get("sha") == commit, repo + " 提交不匹配")
        except HTTPError as error:
            raise ValueError(repo + " 提交检查失败，HTTP " + str(error.code)) from None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-commits", action="store_true")
    args = parser.parse_args()
    raw = (Path(__file__).resolve().parents[1] / "index.json").read_bytes()
    require(len(raw) <= 524288, "索引超过512 KiB")
    references = validate(json.loads(raw))
    if args.check_commits:
        check_commits(references)
    print("索引通过，插件版本来源数 " + str(len(references)))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from None
