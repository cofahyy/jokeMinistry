# STRIDE Analysis: POST /login

| Threat | Attack Scenario | Current Mitigation | Gap? | OWASP Category |
|--------|----------------|-------------------|------|----------------|
| **S** — Spoofing |Attacker attempts to use another user's credentials to gain access through brute force. |login checks if the username exists and makes sure the password matches before user can log in. | someone has written down the password so someone could use that password | A07|
| **T — Tampering** | Attacker sends malformed JSON, missing fields, or wrong data types to /login to try to break or manipulate login processing. | The login route now validates the request body and checks that username and password are non-empty strings before continuing. | No — this specific input validation gap was addressed by rejecting invalid login input with a 400 response. | Outside OWASP selection |
| **R** — Repudiation |User account gets disabled and says it should not be when it is supposed to be. |No protection for this right now because login attempts and unsucessful logins are not recorded/logged. | the users could use mutiple accounts | A09|
| **I** — Info Disclosure |Attack expolits login error to gain access to database of account information. |Login does not show database details/technical errors during normal use, but messages might show signs that an account exists | the attcks could explit more than the login error, how about the entering an joke etc. | A02|
| **D** — Denial of Service |Attacker floods the login with thousands of requests. |No rate limiting or lockout for repeated attempts. | the rateing limit could be to large letting the attack contuine |A05 |
| **E** — Elevation of Privilege |The attacker logins into an admin acccount or changes their account role. |The app uses the role saved to the user account, but it could not be strong enough if users can choose their own role | no seprate passwords for role changes| A01|
