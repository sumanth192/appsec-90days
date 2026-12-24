**CA Cert --**

**For Chrome**
1. Open Burp Suite.
2. Go to **Proxy** tab and click on **Open Browser**.
3. Enter `http://burp/` in the address bar and click **CA Certificate** to download it.
4. Open your regular Chrome browser and navigate to `chrome://certificate-manager/localcerts/usercerts`.
5. Click **Trusted Certificates**.
6. Click **Import**.
7. Select `cacert.der` file you just downloaded.
    
**For Firefox**
1. Open your regular Firefox browser and navigate to `about:preferences#connectionSecurity`.
2. Scroll to bottom and open **Manage Certificates**.
3. Switch to **Authorities** tab before clicking **Import**.
4. Select `cacert.der` file.
5. check **Trust this CA to identify websites**, otherwise HTTPS interception will fail.

Configure Browser's proxy to route traffic through Burp.

**Configuring Browser's proxy to Burp**

**Firefox**
1. Open Burp Suite.
2. Go to **Proxy** tab and click on **Proxy settings**.
3. Note Proxy listeners interface address e.g.,`127.0.0.1:8080`.
4. Open Firefox enter `about:preferences#connectionSecurity` in the address bar.
5. Click **Configure proxy** and select manual proxy configuration.
6. Enter interface address HTTP-`127.0.0.1` Port-`8080` and tick **Also use this proxy for HTTPS**.

**Chrome**
1. Open Chrome enter `chrome://settings/system` in the address bar.
2. Click **Open your computers proxy settings**.
3. Under **Manual proxy setup**, click **Set up** and toggle it on.
4. Enter interface address Proxy IP address-`127.0.0.1` Port-`8080` and save.

Note: Turn the manual proxy off when Burp is closed, or your internet will break.

Now you are ready to intercept HTTPS traffic.*
