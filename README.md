# LikelyList
Statistically likely username generator
```zsh
python3 LikelyList.py


    ▗▖   ▗▄▄▄▖▗▖ ▗▖▗▄▄▄▖▗▖ ▗▖  ▗▖    ▗▖   ▗▄▄▄▖ ▗▄▄▖▗▄▄▄▖
    ▐▌     █  ▐▌▗▞▘▐▌   ▐▌  ▝▚▞▘     ▐▌     █  ▐▌     █  
    ▐▌     █  ▐▛▚▖ ▐▛▀▀▘▐▌   ▐▌      ▐▌     █   ▝▀▚▖  █  
    ▐▙▄▄▖▗▄█▄▖▐▌ ▐▌▐▙▄▄▖▐▙▄▄▖▐▌      ▐▙▄▄▖▗▄█▄▖▗▄▄▞▘  █  
    
        Statistically Likely Username List Generator
============================================================
SELECT USERNAME WORDLIST:
============================================================
  1. first.last (john.smith)
  2. flast (jsmith)
  3. flast2 (jsmith2)
  4. lastf (smithj)
  5. Custom URL
============================================================
[?] Select wordlist (1-5): 

[*] Fetching wordlist from: https://raw.githubusercontent.com/insidetrust/statistically-likely-usernames/master/john.smith.txt
[+] Loaded 248,231 usernames

============================================================
SELECT OUTPUT FORMAT:
============================================================
  1. Email format     (username@domain.com)
  2. NTLM format      (DOMAIN\username)
  3. Username only    (username)
============================================================
[?] Select output format (1-3): 1

[?] Enter email domain (e.g., company.com): domain.com

[?] Enter output filename (default: emails.txt): emails.txt

[*] Writing to file...
[+] Successfully wrote 248,231 entries to 'emails.txt'

============================================================
[+] COMPLETE!
============================================================

[*] Preview (first 5 entries):
    john.smith@domain.com
    david.smith@domain.com
    michael.smith@domain.com
    chris.smith@domain.com
    mike.smith@domain.com
    ... and 248,226 more
```
