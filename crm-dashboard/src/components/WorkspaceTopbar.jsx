import NotificationBell from './NotificationBell';
import UserProfileMenu from './UserProfileMenu';

const WorkspaceTopbar = ({ title, role }) => {
  return (
    <header className="app-topbar sticky top-0 z-40 flex h-[4.5rem] items-center gap-4 border-b border-slate-200 bg-white/95 px-4 backdrop-blur sm:px-6">
      <div className="min-w-0 shrink-0">
        <h1 className="ui-title truncate text-lg font-semibold">{title}</h1>
        {title === 'Dashboard' && (
          <p className="ui-muted hidden text-xs sm:block">Overview of your company activity</p>
        )}
      </div>

      <div className="ml-auto flex min-w-0 items-center gap-2">
        <NotificationBell role={role} />
        <UserProfileMenu role={role} />
      </div>
    </header>
  );
};

export default WorkspaceTopbar;
