"""Pin the repository the bot tests run against, so a fork's CI exercises the same fixtures."""
import os

os.environ["GITHUB_REPOSITORY"] = "c0wb0yp0tat0/the-elephant"
os.environ.pop("ELEPHANT_REPOSITORY", None)
