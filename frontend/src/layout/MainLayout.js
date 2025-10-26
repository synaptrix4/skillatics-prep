import React from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Box,
  AppBar,
  Toolbar,
  Typography,
  Drawer,
  List,
  ListItem,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  IconButton,
  Button,
  Divider,
  useTheme,
  useMediaQuery
} from '@mui/material';
import {
  Dashboard,
  Quiz,
  Code,
  Leaderboard,
  AdminPanelSettings,
  School,
  Logout,
  Menu as MenuIcon,
  Analytics,
  HealthAndSafety,
  FileDownload
} from '@mui/icons-material';
import { useAuth } from '../context/AuthContext';
import NotificationSystem from '../components/NotificationSystem';

const drawerWidth = 240;

const MainLayout = ({ children }) => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const [mobileOpen, setMobileOpen] = React.useState(false);
  const navigate = useNavigate();
  const { user, logout, hasRole, hasAnyRole } = useAuth();

  const handleDrawerToggle = () => {
    setMobileOpen(!mobileOpen);
  };

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const menuItems = [
    {
      text: 'Dashboard',
      icon: <Dashboard />,
      path: '/dashboard',
      roles: ['student', 'tpo', 'admin']
    },
    {
      text: 'Take Quiz',
      icon: <Quiz />,
      path: '/quiz',
      roles: ['student', 'tpo', 'admin']
    },
    {
      text: 'Code Editor',
      icon: <Code />,
      path: '/code-editor',
      roles: ['student', 'tpo', 'admin']
    },
    {
      text: 'Advanced Analytics',
      icon: <Analytics />,
      path: '/advanced-analytics',
      roles: ['student', 'tpo', 'admin']
    },
    {
      text: 'Leaderboard',
      icon: <Leaderboard />,
      path: '/leaderboard',
      roles: ['student', 'tpo', 'admin']
    },
    {
      text: 'TPO Dashboard',
      icon: <School />,
      path: '/tpo-dashboard',
      roles: ['tpo', 'admin']
    },
    {
      text: 'Data Export',
      icon: <FileDownload />,
      path: '/data-export',
      roles: ['tpo', 'admin']
    },
    {
      text: 'System Health',
      icon: <HealthAndSafety />,
      path: '/system-health',
      roles: ['admin']
    },
    {
      text: 'Admin Panel',
      icon: <AdminPanelSettings />,
      path: '/admin',
      roles: ['admin']
    }
  ];

  const filteredMenuItems = menuItems.filter(item => 
    hasAnyRole(item.roles)
  );

  const drawer = (
    <Box>
      <Toolbar>
        <Typography variant="h6" noWrap component="div">
          Skillatics
        </Typography>
      </Toolbar>
      <Divider />
      <List>
        {filteredMenuItems.map((item) => (
          <ListItem key={item.text} disablePadding>
            <ListItemButton onClick={() => navigate(item.path)}>
              <ListItemIcon>
                {item.icon}
              </ListItemIcon>
              <ListItemText primary={item.text} />
            </ListItemButton>
          </ListItem>
        ))}
      </List>
    </Box>
  );

  return (
    <Box sx={{ display: 'flex' }}>
      <AppBar
        position="fixed"
        sx={{
          width: { md: `calc(100% - ${drawerWidth}px)` },
          ml: { md: `${drawerWidth}px` },
        }}
      >
        <Toolbar>
          <IconButton
            color="inherit"
            aria-label="open drawer"
            edge="start"
            onClick={handleDrawerToggle}
            sx={{ mr: 2, display: { md: 'none' } }}
          >
            <MenuIcon />
          </IconButton>
          <Typography variant="h6" noWrap component="div" sx={{ flexGrow: 1 }}>
            Skillatics - Welcome, {user?.email}
          </Typography>
          <NotificationSystem />
          <Button color="inherit" onClick={handleLogout}>
            <Logout sx={{ mr: 1 }} />
            Logout
          </Button>
        </Toolbar>
      </AppBar>
      
      <Box
        component="nav"
        sx={{ width: { md: drawerWidth }, flexShrink: { md: 0 } }}
      >
        {/* Mobile drawer */}
        <Drawer
          variant="temporary"
          open={mobileOpen}
          onClose={handleDrawerToggle}
          ModalProps={{
            keepMounted: true, // Better open performance on mobile.
          }}
          sx={{
            display: { xs: 'block', md: 'none' },
            '& .MuiDrawer-paper': { boxSizing: 'border-box', width: drawerWidth },
          }}
        >
          {drawer}
        </Drawer>
        
        {/* Desktop drawer */}
        <Drawer
          variant="permanent"
          sx={{
            display: { xs: 'none', md: 'block' },
            '& .MuiDrawer-paper': { boxSizing: 'border-box', width: drawerWidth },
          }}
          open
        >
          {drawer}
        </Drawer>
      </Box>
      
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          p: 3,
          width: { md: `calc(100% - ${drawerWidth}px)` },
        }}
      >
        <Toolbar />
        {children}
      </Box>
    </Box>
  );
};

export default MainLayout;

