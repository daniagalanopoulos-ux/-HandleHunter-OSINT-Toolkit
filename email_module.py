import dns.resolver

def check_email_domain(email):
    """
    Takes an email address, extracts the domain, and looks up its MX 
    (Mail Exchange) records to see who hosts their email.
    """
    print(f"[*] Analyzing email: {email}...")
    
    try:
        # Check if the user actually included an '@' symbol
        if '@' not in email:
            return {"status": "ERROR", "message": "Invalid email format. Missing '@'."}
            
        # Split 'target@gmail.com' into ['target', 'gmail.com'] and grab the second part
        domain = email.split('@')[1]
        
        # Ask the internet for the MX (Mail Exchange) records for this domain
        records = dns.resolver.resolve(domain, 'MX')
        
        mx_list = []
        for rdata in records:
            # Clean up the output and add it to our list
            mx_list.append(str(rdata.exchange).rstrip('.'))
            
        return {
            "status": "SUCCESS", 
            "domain": domain, 
            "mx_records": mx_list
        }
        
    except dns.resolver.NXDOMAIN:
        return {"status": "ERROR", "message": "Domain does not exist."}
    except dns.resolver.NoAnswer:
        return {"status": "ERROR", "message": "Domain exists, but has no email servers."}
    except Exception as e:
        return {"status": "ERROR", "message": f"An error occurred: {e}"}


#if __name__ == "__main__":
    # Let's test it with a generic protonmail address
    #target = "test@protonmail.com"
    #print(check_email_domain(target))