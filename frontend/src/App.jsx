import { useEffect, useState } from "react";
import { getNotes, createNote, deleteNote } from "./api/notesApi";

import NoteForm from "./components/NoteForm";
import NoteList from "./components/NoteList";

function App() {
  const [notes, setNotes] = useState([]);

  const loadNotes = async () => {
    const res = await getNotes();
    setNotes(res.data);
  };

  useEffect(() => {
    loadNotes();
  }, []);

  const handleAdd = async (note) => {
    await createNote(note);
    loadNotes();
  };

  const handleDelete = async (id) => {
    await deleteNote(id);
    loadNotes();
  };

  return (
    <div>
      <h1>Notes App</h1>
      <NoteForm onAdd={handleAdd} />
      <NoteList notes={notes} onDelete={handleDelete} />
    </div>
  );
}

export default App;