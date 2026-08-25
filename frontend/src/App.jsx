import React, {useEffect, useMemo, useState} from 'react';
import {eventApi} from './services/api';

const seed = [
 {id:1,title:'Project Review',start:'2026-08-25T10:00',end:'2026-08-25T11:00',category:'Work',location:'Online'},
 {id:2,title:'Team Meeting',start:'2026-08-27T14:00',end:'2026-08-27T15:00',category:'Team',location:'Room A'},
 {id:3,title:'Study Session',start:'2026-08-29T18:00',end:'2026-08-29T19:30',category:'Study',location:'Library'}
];

function App(){
 const [events,setEvents]=useState(seed), [view,setView]=useState('month'), [selected,setSelected]=useState(null);
 const [form,setForm]=useState({title:'',start:'2026-08-25T09:00',end:'2026-08-25T10:00',category:'Work',location:'',description:''});
 const [message,setMessage]=useState('');
 const days=Array.from({length:31},(_,i)=>i+1);
 const eventForDay=d=>events.filter(e=>new Date(e.start).getDate()===d);
 const save=async e=>{
   e.preventDefault();
   if(!form.title.trim()){setMessage('Event title is required.');return}
   try{
     if(selected){const r=await eventApi.update(selected,form);setEvents(x=>x.map(v=>v.id===selected?r.data:v));}
     else {const r=await eventApi.create(form);setEvents(x=>[...x,r.data]);}
     setMessage('Saved successfully'); setSelected(null); setForm({title:'',start:'2026-08-25T09:00',end:'2026-08-25T10:00',category:'Work',location:'',description:''});
   }catch{setMessage('Backend unavailable — saved locally for demo.'); setEvents(x=>[...x,{...form,id:Date.now()}]);}
 };
 const edit=e=>{setSelected(e.id);setForm(e);window.scrollTo({top:0,behavior:'smooth'})};
 const remove=async id=>{try{await eventApi.remove(id)}catch{} setEvents(x=>x.filter(e=>e.id!==id));};
 return <div className="app">
  <header><div><h1>Smart Calendar</h1><p>Hello World • React + Django Major Project</p></div><button onClick={()=>{setSelected(null);setMessage('');}}>+ New Event</button></header>
  <section className="toolbar"><button onClick={()=>setView('month')}>Month</button><button onClick={()=>setView('week')}>Week</button><button onClick={()=>setView('day')}>Day</button><span className="today">August 2026</span></section>
  <main>
   <section className="calendar">
    <div className="weekdays">{['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].map(x=><b key={x}>{x}</b>)}</div>
    {view==='month'?<div className="grid">{days.map(d=><div className="cell" key={d}><strong>{d}</strong>{eventForDay(d).map(e=><div className="event" key={e.id} onClick={()=>edit(e)}><span>{new Date(e.start).toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'})}</span> {e.title}<button onClick={(ev)=>{ev.stopPropagation();remove(e.id)}}>×</button></div>)}</div>)}</div>:
    <div className="largeview"><h2>{view.toUpperCase()} VIEW</h2>{events.map(e=><div className="event row" key={e.id} onClick={()=>edit(e)}>{e.title} — {new Date(e.start).toLocaleString()}</div>)}</div>}
   </section>
   <aside className="panel"><h2>{selected?'Edit Event':'Create Event'}</h2><form onSubmit={save}>
    <label>Title<input value={form.title} onChange={e=>setForm({...form,title:e.target.value})}/></label>
    <label>Start<input type="datetime-local" value={form.start} onChange={e=>setForm({...form,start:e.target.value})}/></label>
    <label>End<input type="datetime-local" value={form.end} onChange={e=>setForm({...form,end:e.target.value})}/></label>
    <label>Category<select value={form.category} onChange={e=>setForm({...form,category:e.target.value})}><option>Work</option><option>Team</option><option>Study</option><option>Personal</option></select></label>
    <label>Location<input value={form.location||''} onChange={e=>setForm({...form,location:e.target.value})}/></label>
    <label>Description<textarea value={form.description||''} onChange={e=>setForm({...form,description:e.target.value})}/></label>
    <button className="primary">Save Event</button>{selected&&<button type="button" className="danger" onClick={()=>{remove(selected);setSelected(null)}}>Delete Event</button>}
    {message&&<p className="message">{message}</p>}</form></aside>
  </main>
  <footer><b>Project Modules:</b> UI • Events • CRUD • REST API • State • Validation • Testing • Deployment</footer>
 </div>
}
export default App;
