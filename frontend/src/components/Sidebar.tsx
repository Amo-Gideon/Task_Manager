import { LayoutDashboard, ListTodo, CheckCircle2 } from "lucide-react";

type SidebarProps = {
  activePage: string;
  onNavigate: (page: string) => void;
  isMobileMenuOpen: boolean;
};

function Sidebar({ activePage, onNavigate, isMobileMenuOpen }: SidebarProps) {
  const navItems = [
    { id: "dashboard", label: "Dashboard", icon: LayoutDashboard },
    { id: "tasks", label: "My Tasks", icon: ListTodo },
    { id: "completed", label: "Completed", icon: CheckCircle2 },
  ];

  return (
    <aside
      className={`fixed inset-y-0 left-0 z-50 min-h-screen w-64 border-r border-[#26364D] bg-[#101B2D] p-6 text-white transition-transform duration-300 md:sticky md:top-0 md:h-screen md:self-start md:translate-x-0 ${
        isMobileMenuOpen ? "translate-x-0" : "-translate-x-full"
      }`}
    >
      <h2 className="mb-10 text-2xl font-bold tracking-tight">
        Task<span className="text-indigo-400">Manager</span>
      </h2>

      <p className="mb-4 px-4 text-xs font-semibold uppercase tracking-wider text-slate-500">
        Workspace
      </p>

      <nav>
        <ul className="space-y-2">
          {navItems.map(({ id, label, icon: Icon }) => (
            <li key={id}>
              <button
                onClick={() => onNavigate(id)}
                className={`flex w-full items-center gap-3 rounded-xl px-4 py-3 text-left text-sm font-medium transition-colors ${
                  activePage === id
                    ? "bg-indigo-500 text-white shadow-lg shadow-indigo-500/20"
                    : "text-slate-400 hover:bg-[#1C2B42] hover:text-white"
                }`}
              >
                <Icon size={20} />
                {label}
              </button>
            </li>
          ))}
        </ul>
      </nav>
    </aside>
  );
}

export default Sidebar;
