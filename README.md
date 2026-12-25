# seal

Texts that leave a Foundation program and come back unchanged: cookies, links to reset a password, tokens
in forms.

- `NewKeys` makes keys of a secret with at least 32 random bytes, which `NewSecret` draws. `AddOld` keeps a
  former secret, so that a new one does not break what is still around.
- `Sign` lets everybody read a text but nobody change it, and `Open` checks it and returns it.
- `Seal` hides a text too, and `Unseal` returns it.

Each text is bound to a purpose and may have an end, in seconds since 1970. A text for one purpose does not
open for another, so a link to confirm an address cannot reset a password.

Texts are signed with HMAC-SHA256 and sealed with AES-256-GCM, with keys derived for each. The secret must be
random. For passwords there is Argon2 in [crypto](https://github.com/mirkobrombin/foundation-crypto).

## Use

```
dependency seal ^0.1.0 registry foundation
```

```foundation
import seal

fn resetLink(keys seal.Keys, user String, now u64) String {
    "https://example.com/reset?t=" + keys.Sign("reset", user, now + 900)
}

fn userOf(keys seal.Keys, token String, now u64) Option<String> {
    keys.Open("reset", token, now)
}
```

`gen/main.py` makes the signed text of the tests with the Python library.

## License

MIT OR Apache-2.0.
