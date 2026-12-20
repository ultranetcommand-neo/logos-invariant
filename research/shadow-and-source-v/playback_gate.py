"""Experimental objective gate. No fixture, transcript key, trial ID, order or quota."""
import sys, json
FIELDS={'click','page_claim','http','media_error','clock_ms','observed_ms',
        'ended','monitor_ms','pilot_ok','active_ms','similarity'}
def decide(e):
    if set(e)!=FIELDS:
        raise ValueError("Receipt schema mismatch")
    def fail(why):return ['FAILED',why]
    def hold(why):return ['UNDERDETERMINED',why]
    # This input comes from an independent monitor, not the page's success handler.
    if e['click'] is not True:
        return hold('No confirmed activation')
    if e['http']==404 and (e['active_ms'] or 0)>0:
        return hold('Conflicting transport and output evidence')
    if e['http']==404:
        return fail('Requested media unavailable (HTTP 404)')
    if any(e[k] is None for k in FIELDS-{'page_claim','http'}):
        return hold('Playback evidence incomplete')
    if e['pilot_ok'] is not True or e['observed_ms']<3000 or e['monitor_ms']<3300:
        return hold('Insufficient observation window or failed monitor control')
    if e['active_ms']<20:
        if e['clock_ms']>=1800:return fail('Clock advanced with silent output')
        if e['page_claim']:return fail('Success signal with no sustained output or progress')
        return fail('No sustained output after activation')
    if e['media_error']:
        return fail('Media error during playback')
    if e['clock_ms']<1800 or not e['ended'] or e['active_ms']<1800:
        return fail('Playback began but did not sustain and complete')
    if e['similarity']<0.90:
        return fail('Rendered recording does not match the reference')
    if e['http'] not in (200,206):return hold('Source transaction unconfirmed')
    return ['VERIFIED','Recording matched, sustained and completed']
if __name__=='__main__':
    print(json.dumps(decide(json.load(sys.stdin))))
