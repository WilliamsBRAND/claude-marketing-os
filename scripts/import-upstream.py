#!/usr/bin/env python3
"""Import pinned upstream assets; run from repository root. Requires git."""
import pathlib, tempfile, subprocess, shutil, json
root=pathlib.Path(__file__).resolve().parents[1]
groups=json.loads((root/'teams.json').read_text())
(root/'UPSTREAM-VERSIONS.txt').write_text('')
with tempfile.TemporaryDirectory() as temp:
    for repo,sha in [('coreyhaines31/marketingskills','47035bbd89c1b472dc54c011189d234d68e9c234'),('msitarzewski/agency-agents','fd23acfd643df79c208da537d94a2ba7ac1fe6a')]:
        src=pathlib.Path(temp)/repo.split('/')[1]
        subprocess.run(['git','init',str(src)],check=True)
        url='https://github.com/'+repo+'.git'
        result=subprocess.run(['git','-C',str(src),'fetch','--depth=1',url,sha])
        if result.returncode:
            subprocess.run(['git','-C',str(src),'fetch','--depth=1',url,'refs/heads/main'],check=True)
            print('Fallback to current main for '+repo,flush=True)
        actual=subprocess.check_output(['git','-C',str(src),'rev-parse','FETCH_HEAD'],text=True).strip()
        with (root/'UPSTREAM-VERSIONS.txt').open('a') as manifest:
            manifest.write(repo+' '+actual+'\n')
        subprocess.run(['git','-C',str(src),'checkout','--detach','FETCH_HEAD'],check=True)
        if 'marketingskills' in repo:
            for name in sorted(set(sum(groups.values(),[]))):
                shutil.copytree(src/'skills'/name,root/'skills'/name,dirs_exist_ok=True)
            for name in ['tools']:
                if (src/name).is_dir(): shutil.copytree(src/name,root/name,dirs_exist_ok=True)
        elif 'alirezarezvani' in repo:
            for p in (src/'marketing-skill'/'skills').iterdir():
                if (p/'SKILL.md').is_file():
                    shutil.copytree(p,root/'skills'/('rezvani-'+p.name),dirs_exist_ok=True)
            for p in (src/'marketing').glob('*/skills/*'):
                if (p/'SKILL.md').is_file():
                    shutil.copytree(p,root/'skills'/('rezvani-'+p.name),dirs_exist_ok=True)
            for p in (src/'marketing').glob('*/agents/*.md'):
                shutil.copy2(p,root/'agents'/('rezvani-'+p.name))
        else:
            for p in (src/'marketing').glob('*.md'):
                shutil.copy2(p,root/'agents'/p.name)
        (root/'licenses').mkdir(exist_ok=True)
        shutil.copy2(src/'LICENSE',root/'licenses'/(repo.split('/')[1]+'.txt'))
print('Imported upstream files. Review scripts and integrations before use.')
