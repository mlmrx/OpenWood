'use client';

import Link from 'next/link';
import { useEffect, useState, type SubmitEvent } from 'react';
import type { ProjectRecord } from '@/lib/domain/types';
import { ArrowUpRight, AudioLines, Play, Plus, ChevronLeft, ChevronRight, Clapperboard, X, Settings2 } from 'lucide-react';
import { useRef } from 'react';
import { pilotBeats, resumeAt, scenes } from '@/lib/pilot';
import '@fontsource/anton/latin-400.css';
import './marquee.css';

function clock(seconds: number) {
  return [Math.floor(seconds / 60), seconds % 60].map(v => String(v).padStart(2, '0')).join(':');
}

export default function Home() {
  const [projects, setProjects] = useState<ProjectRecord[]>([]);
  const [premise, setPremise] = useState('');
  const [title, setTitle] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [formMessage, setFormMessage] = useState('');
  const dialog = useRef<HTMLDialogElement>(null);
  const strip = useRef<HTMLDivElement>(null);
  const [resume, setResume] = useState(0);
  function slide(direction: number) {
    const row = strip.current;
    if (row) row.scrollBy({ left: direction * row.clientWidth * .85 });
  }

  useEffect(() => {
    const refresh = () => setResume(resumeAt());
    const frame = requestAnimationFrame(refresh);
    window.addEventListener('pageshow', refresh);
    window.addEventListener('storage', refresh);
    return () => {
      cancelAnimationFrame(frame);
      window.removeEventListener('pageshow', refresh);
      window.removeEventListener('storage', refresh);
    };
  }, []);

  useEffect(() => {
    let active = true;
    fetch('/api/projects')
      .then(async (response) => {
        if (!response.ok) throw new Error('Could not load the studio slate.');
        return await response.json() as { projects?: ProjectRecord[] };
      })
      .then((data) => { if (active) setProjects(data.projects ?? []); })
      .catch(() => { if (active) setFormMessage('The local studio database is starting. The Dead Air demo is still available.'); });
    return () => { active = false; };
  }, []);

  async function createProduction(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    if (submitting) return;
    const form = new FormData(event.currentTarget);
    const cleanPremise = premise.trim();
    if (cleanPremise.length < 20) {
      setFormMessage('Give the story at least one clear dramatic sentence.');
      return;
    }
    setSubmitting(true);
    setFormMessage('Capturing the brief and opening your production room…');
    try {
      const response = await fetch('/api/projects', {
        method: 'POST',
        headers: { 'content-type': 'application/json', 'x-openwood-request': 'studio' },
        body: JSON.stringify({
          title: title.trim() || cleanPremise.split(/[.!?]/)[0].split(' ').slice(0, 5).join(' '),
          premise: cleanPremise,
          audience: form.get('audience'), genre: form.get('genre'), aspectRatio: form.get('aspectRatio'),
          episodeCount: Number(form.get('episodeCount')), targetDurationSec: Number(form.get('targetDurationSec')),
          language: 'English', contentRating: form.get('contentRating'), boundaries: form.get('boundaries'),
        }),
      });
      const data = await response.json() as { project?: ProjectRecord; error?: string };
      if (!response.ok || !data.project) throw new Error(data.error ?? 'The production could not be created.');
      window.location.assign(`/productions/${data.project.id}`);
    } catch (error) {
      setFormMessage(error instanceof Error ? error.message : 'The production could not be created.');
      setSubmitting(false);
    }
  }

  return (
    <main className="cinema" id="home">
      <header className="mast">
        <a href="#home" className="wordmark"><AudioLines/>OPENWOOD</a>
        <nav><a href="#home">Theater</a><a href="#scenes">Scenes</a><a href="#slate">My studio</a></nav>
        <Link href="/settings/providers" aria-label="Provider settings"><Settings2 size={20}/></Link>
        <button onClick={() => dialog.current?.showModal()}><Plus size={17}/>New production</button>
      </header>
      <section className="bill">
        <div className="billing"><i/> OpenWood original</div>
        <h1>Dead Air</h1>
        <div className="facts">Mystery thriller <b/> 1m 32s <b/> Animated short <span>TV-14</span></div>
        <p>Twelve minutes before a bridge collapses, Mara hears the emergency broadcast. The voice on the radio is hers.</p>
        <div className="tickets">
          <Link href={`/watch/dead-air?t=${resume}`}><Play fill="currentColor"/>{resume ? 'Resume ' + clock(resume) : 'Watch pilot'}</Link>
          <Link href="/productions/prj_dead_air"><Clapperboard/>Production room</Link>
        </div>
      </section>
      <section id="scenes">
        <div className="reel-title"><h2>Scenes</h2><span>Episode 01 &nbsp; / &nbsp; 11:59</span>
          <button onClick={() => slide(-1)} aria-label="Previous scenes"><ChevronLeft/></button>
          <button onClick={() => slide(1)} aria-label="Next scenes"><ChevronRight/></button>
        </div>
        <div className="reel" ref={strip}>
          {pilotBeats.map(({at,duration},i) => <Link key={at} href={`/watch/dead-air?t=${at}`}>
            <div style={{backgroundImage: `url(/scene-${i}.webp)`}}><Play fill="white"/><time>{clock(at)}</time>
            {resume >= at && resume < at + duration && resume > 0 && <i style={{width: (resume-at)/duration*100+'%'}}/>}</div>
            <span>0{i+1}</span>{scenes[i]}
          </Link>)}
        </div>
      </section>
      <dialog ref={dialog} aria-labelledby="new-title">
        <div className="brief-card">
          <button className="dismiss" aria-label="Close" onClick={() => dialog.current?.close()}><X/></button>
          <h2 id="new-title">New production</h2>
            <form className="brief-form" onSubmit={createProduction}>
              <label htmlFor="premise">What should we make?</label>
              <div className="brief-input-wrap">
                <input
                  aria-label="Working title"
                  className="title-input"
                  name="title"
                  onChange={(event) => setTitle(event.target.value)}
                  placeholder="Working title (optional)"
                  value={title}
                />
                <textarea
                  id="premise"
                  name="premise"
                  placeholder="A disgraced chef discovers every dish reveals one memory from the person who eats it…"
                  rows={4}
                  onChange={(event) => setPremise(event.target.value)}
                  value={premise}
                />
                <div className="brief-fields">
                  <label><span>Genre</span><input name="genre" defaultValue="Mystery drama" /></label>
                  <label><span>Audience</span><input name="audience" defaultValue="Mobile thriller audience, 18–34" /></label>
                  <label><span>Frame</span><select name="aspectRatio" defaultValue="9:16"><option>9:16</option><option>16:9</option><option>2.39:1</option></select></label>
                  <label><span>Episodes</span><input name="episodeCount" type="number" min="1" max="30" defaultValue="8" /></label>
                  <label><span>Seconds</span><input name="targetDurationSec" type="number" min="30" max="600" defaultValue="90" /></label>
                  <label><span>Rating</span><select name="contentRating" defaultValue="TV-14"><option>TV-PG</option><option>TV-14</option><option>TV-MA</option></select></label>
                </div>
                <label className="boundaries-label"><span>Hard boundaries</span><input name="boundaries" placeholder="No graphic violence; original voices only" /></label>
                <button type="submit" disabled={submitting}><Plus /> {submitting ? 'Building packet…' : 'Create production'}</button>
              </div>
              <output className="form-message" aria-live="polite">{formMessage}</output>
            </form>
            <div className="brief-prompts" aria-label="Suggested formats">
              <button type="button" onClick={() => setPremise('Two rival wedding photographers discover their cameras show the same ceremony twenty years in the future.')}>Romantic suspense</button>
              <button type="button" onClick={() => setPremise('Inside one stalled elevator, six strangers receive a text saying only five of them will leave.')}>One location</button>
              <button type="button" onClick={() => setPremise('A night-shift paramedic realizes every voicemail she deletes changes the patient waiting at her next call.')}>90-second pilot</button>
            </div>
        </div>
      </dialog>
        <section className="slate-section" id="slate" aria-labelledby="slate-heading">
          <div className="section-heading">
            <div><p className="kicker">Current slate</p><h2 id="slate-heading">My studio</h2></div>
            <span className="count-mark">{projects.length || 1} active</span>
          </div>
          <div className="slate-list">
            {(projects.length ? projects : [{ id: 'prj_dead_air', title: 'Dead Air', state: 'PRODUCING', progress: 64, aspectRatio: '9:16', updatedAt: '2026-09-01T19:20:00.000Z' } as ProjectRecord]).map((project) => (
              <Link className="slate-row" href={`/productions/${project.id}`} key={project.id}>
                <span className="slate-index">{String(projects.findIndex((item) => item.id === project.id) + 1 || 1).padStart(2, '0')}</span>
                <span><strong>{project.title}</strong><small>{project.aspectRatio} · {project.state.replaceAll('_', ' ')}</small></span>
                <span className="slate-progress"><i style={{ width: `${project.progress}%` }} /></span>
                <span>{project.progress}%</span><ArrowUpRight />
              </Link>
            ))}
          </div>
        </section>

      <footer><span>OpenWood Studio</span><a href="https://github.com/mlmrx/OpenWood">GitHub ↗</a></footer>
    </main>
  );
}
