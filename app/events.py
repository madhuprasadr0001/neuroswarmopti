import asyncio, json, os
try:
    from nats.aio.client import Client as NATS
except Exception:
    NATS = None

async def _publish(subject, payload):
    if NATS is None: return False
    nc=NATS()
    try:
        await nc.connect(os.getenv('NATS_URL','nats://localhost:4222'))
        await nc.publish(f'neuroswarm.{subject}', json.dumps(payload).encode())
        await nc.flush()
        return True
    except Exception:
        return False
    finally:
        try: await nc.close()
        except Exception: pass

def publish(subject,payload):
    try: return asyncio.run(_publish(subject,payload))
    except Exception: return False
