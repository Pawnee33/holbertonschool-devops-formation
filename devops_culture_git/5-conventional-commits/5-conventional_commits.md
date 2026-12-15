```
21617fb (HEAD -> main, origin/main, origin/HEAD) docs: add README for HolbieBot
58ec886 test: add unit tests for validate_energy
2ea2859 refactor: extract energy validation into validate_energy function
5751f88 fix: keep energy between 0 and 100
32be87b feat: add deploy function in devops_bot.py
```

* feat: This is a new feature. HolbieBot can now deploy, which it couldn’t do before.

* fix: The previous behaviour was incorrect. The bot accepted impossible energy values, such as 150 or -20.

* refactor: The behaviour remains unchanged. Only the organisation of the code has changed.

* test: The files added are only used to test the code.

* docs: We’ve simply added explanations for other developers, without changing the code.
