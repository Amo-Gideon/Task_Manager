import { Check, Trash2, Pencil } from "lucide-react";
import { useState } from "react";

type TaskItemProps = {
  title: string;
  completed: boolean;
  onToggle: () => void;
  onDelete: () => void;
  onEdit: (newTitle: string) => void;
};

function TaskItem({
  title,
  completed,
  onToggle,
  onDelete,
  onEdit,
}: TaskItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [editedTitle, setEditedTitle] = useState(title);

  return (
    <div className="flex flex-wrap items-center gap-3 border-b border-[#26364D] py-4 last:border-0">
      {isEditing ? (
        <input
          type="text"
          value={editedTitle}
          onChange={(event) => setEditedTitle(event.target.value)}
          className="min-w-0 w-full flex-1 basis-full rounded-lg border border-[#34465F] bg-[#101B2D] px-3 py-2 text-white outline-none focus:border-indigo-400 sm:w-auto sm:basis-auto"
        />
      ) : (
        <p
          className={`min-w-0 w-full flex-1 basis-full sm:w-auto sm:basis-auto ${
            completed ? "text-slate-500 line-through" : "text-slate-100"
          }`}
        >
          {title}
        </p>
      )}

      <span
        className={`w-28 shrink-0 rounded-full px-3 py-1 text-center text-xs font-medium ${
          completed
            ? "bg-emerald-400/10 text-emerald-400"
            : "bg-amber-400/10 text-amber-400"
        }`}
      >
        {completed ? "Completed" : "Pending"}
      </span>

      <button
        onClick={onToggle}
        title="Toggle completion"
        className="flex w-20 shrink-0 items-center justify-center gap-2 rounded-lg bg-[#26364D] px-3 py-2 text-xs text-slate-200 transition-colors hover:bg-[#34465F]"
      >
        <Check size={14} />
        {completed ? "Undo" : "Complete"}
      </button>

      {isEditing ? (
        <>
          <button
            onClick={() => {
              const trimmedTitle = editedTitle.trim();
              if (!trimmedTitle) return;
              onEdit(trimmedTitle);
              setIsEditing(false);
            }}
            className="rounded-lg bg-emerald-400/10 px-3 py-2 text-xs text-emerald-400 hover:bg-emerald-400/20"
          >
            Save
          </button>

          <button
            onClick={() => {
              setEditedTitle(title);
              setIsEditing(false);
            }}
            className="rounded-lg bg-[#26364D] px-3 py-2 text-xs text-slate-300 hover:bg-[#34465F]"
          >
            Cancel
          </button>
        </>
      ) : (
        <button
          onClick={() => {
            setEditedTitle(title);
            setIsEditing(true);
          }}
          title="Edit task"
          className="flex w-20 shrink-0 items-center justify-center gap-2 rounded-lg bg-indigo-400/10 px-3 py-2 text-xs text-indigo-400 hover:bg-indigo-400/20"
        >
          <Pencil size={14} />
          Edit
        </button>
      )}

      <button
        onClick={onDelete}
        title="Delete task"
        className="flex w-20 shrink-0 items-center justify-center gap-2 rounded-lg bg-red-400/10 px-3 py-2 text-xs text-red-400 hover:bg-red-400/20"
      >
        <Trash2 size={14} />
        Delete
      </button>
    </div>
  );
}

export default TaskItem;
