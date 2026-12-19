"""Extract only the five-number summaries and checks needed for this study."""
from pathlib import Path
from decimal import Decimal as D
import json, hashlib, csv, sys, io

ROOT=Path(__file__).resolve().parent
PIN='6e198c5514f47b5a0a062c4730f9e733fe369398e6961dbb8fc2c9fc72aff51e'
NODES='ABCDE'
BASENAME='results_human_mito_aging_h20/human_mito_atlas_h20_aging_results.json'
URL='https://raw.githubusercontent.com/Dr-Logvinovich/mito-torus-atlas-part2/9f65031e46c745f37e2bd6402be8ec4cd384f358/'+BASENAME

def extract(data):
    if hashlib.sha256(data).hexdigest()!=PIN:
        raise ValueError('Unexpected source SHA-256')
    h=json.loads(data,parse_float=D)['track_h20']
    output=io.StringIO()
    wr=csv.writer(output,lineterminator='\n')
    wr.writerow(['profile','panel','cohort',*NODES,'AB','BC','CD','DE','EA','reported_peak','peak_value','nodes_in_network','lambda_control','lambda_comparison'])
    for panel,rows in [('human',h['contrasts']),('rodent',h['cross_species_aging']['contrasts'])]:
        for i,r in enumerate(rows,1):
            t=r['torus_descent']
            assert t['valid'] and t['layers']==r['layer_log2FC']
            vals=[v for k,v in sorted(t['layers'].items())]
            labs=['D_1to2','D_2to3','D_3to4','D_4to5','D_5to1_Return']
            edges=[t['edges'][k] for k in labs]
            peak=labs.index(t['max_internal_rupture_edge'])
            network=r['coupling_rupture'].get('organelle_network',{})
            assert len(vals)==5 and peak<4
            net=([network['n_organelles'],network['fiedler_lambda2_ctl'],network['fiedler_lambda2_trt']]
                 if network.get('valid') else ['','',''])
            wr.writerow([panel[0].upper()+f'{i:02d}',panel,r['cohort'],*vals,*edges,
                         NODES[peak:peak+2],t['max_internal_rupture_delta'],*net])
    return output.getvalue().encode('utf-8')

if __name__=='__main__':
    result=extract(Path(sys.argv[1]).read_bytes())
    if '--write' in sys.argv:
        (ROOT/'data/profiles.csv').write_bytes(result)
    elif result!=(ROOT/'data/profiles.csv').read_bytes():
        raise ValueError('The pinned file and extracted table differ')
    print('PASS pinned input and 28 summary rows')
