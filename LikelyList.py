#!/usr/bin/env python3
"""
LikelyList - Statistically Likely Username List Generator
Converts statistically likely username lists to email/NTLM/username format
"""

import sys
import urllib.request
import urllib.error


# Remote wordlist URLs
WORDLISTS = {
    '1': {
        'name': 'first.last (john.smith)',
        'url': 'https://raw.githubusercontent.com/insidetrust/statistically-likely-usernames/master/john.smith.txt'
    },
    '2': {
        'name': 'flast (jsmith)',
        'url': 'https://raw.githubusercontent.com/insidetrust/statistically-likely-usernames/master/jsmith.txt'
    },
    '3': {
        'name': 'flast2 (jsmith2)',
        'url': 'https://raw.githubusercontent.com/insidetrust/statistically-likely-usernames/master/jsmith2.txt'
    },
    '4': {
        'name': 'lastf (smithj)',
        'url': 'https://raw.githubusercontent.com/insidetrust/statistically-likely-usernames/master/smithj.txt'
    },
    '5': {
        'name': 'Custom URL',
        'url': None
    }
}


def fetch_wordlist(url):
    """Fetch wordlist from URL and return as list of lines."""
    print(f"[*] Fetching wordlist from: {url}")
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            content = response.read().decode('utf-8')
            lines = [line.strip() for line in content.split('\n') if line.strip()]
            return lines
    except urllib.error.URLError as e:
        print(f"[!] Error fetching URL: {e}")
        return None
    except Exception as e:
        print(f"[!] Error: {e}")
        return None


def main():
    print()
    print(r"""
    ╦  ┬┬┌─┌─┐┬ ┬ ┬  ┬┌─┐┌┬┐
    ║  ││├┴┐├┤ │ └┬┘  │  │└─┐│ │
    ╩═╝┴┴┴ ┴└─┘┴─┘┴  ┴─┘┴└─┘ ┴
    """)
    print("    Statistically Likely Username List Generator")
    print("    For Security Testing & Penetration Testing")
    print("=" * 60)
    print()
    
    # Display format options
    print("=" * 60)
    print("SELECT USERNAME WORDLIST:")
    print("=" * 60)
    for key, info in WORDLISTS.items():
        print(f"  {key}. {info['name']}")
    print("=" * 60)
    
    format_choice = input("[?] Select wordlist (1-5): ").strip()
    print()
    
    # Determine URL based on choice
    if format_choice in WORDLISTS:
        if format_choice == '5':
            custom_url = input("[?] Enter custom wordlist URL: ").strip()
            if not custom_url:
                print("[!] URL is required!")
                sys.exit(1)
            url = custom_url
        else:
            url = WORDLISTS[format_choice]['url']
    else:
        print("[!] Invalid choice. Using first.last format.")
        url = WORDLISTS['1']['url']
    
    # Fetch usernames
    usernames = fetch_wordlist(url)
    if usernames is None:
        sys.exit(1)
    
    print(f"[+] Loaded {len(usernames):,} usernames")
    print()
    
    # Ask for output format
    print("=" * 60)
    print("SELECT OUTPUT FORMAT:")
    print("=" * 60)
    print("  1. Email format     (username@domain.com)")
    print("  2. NTLM format      (DOMAIN\\username)")
    print("  3. Username only    (username)")
    print("=" * 60)
    
    output_format = input("[?] Select output format (1-3): ").strip()
    print()
    
    domain = None
    ntlm_domain = None
    
    if output_format == '1':
        # Email format
        domain = input("[?] Enter email domain (e.g., company.com): ").strip()
        if not domain:
            print("[!] Domain is required!")
            sys.exit(1)
    elif output_format == '2':
        # NTLM format
        ntlm_domain = input("[?] Enter NTLM domain name (e.g., CORP): ").strip().upper()
        if not ntlm_domain:
            print("[!] NTLM domain is required!")
            sys.exit(1)
    elif output_format == '3':
        # Username only - no additional input needed
        print("[*] Output will contain usernames only")
    else:
        print("[!] Invalid choice. Using username only format.")
        output_format = '3'
    
    print()
    
    # Get output filename
    output_file = input("[?] Enter output filename (default: emails.txt): ").strip()
    if not output_file:
        output_file = "emails.txt"
    
    # Generate output
    print()
    print("[*] Writing to file...")
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            for username in usernames:
                if output_format == '1':
                    # Email format
                    line = f"{username}@{domain}"
                elif output_format == '2':
                    # NTLM format
                    line = f"{ntlm_domain}\\{username}"
                else:
                    # Username only
                    line = username
                
                f.write(line + '\n')
        
        print(f"[+] Successfully wrote {len(usernames):,} entries to '{output_file}'")
        print()
        print("=" * 60)
        print("[+] COMPLETE!")
        print("=" * 60)
        
        # Show preview
        print("\n[*] Preview (first 5 entries):")
        with open(output_file, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f):
                if i >= 5:
                    break
                print(f"    {line.strip()}")
        
        if len(usernames) > 5:
            print(f"    ... and {len(usernames) - 5:,} more")
        
    except Exception as e:
        print(f"[!] Error writing to '{output_file}': {e}")
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Interrupted by user")
        sys.exit(0)
