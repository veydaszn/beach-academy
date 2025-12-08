# Beach Academy Frontend

Modern, responsive React frontend for the Beach Academy Management System.

## Features

- 🎨 Beautiful UI with Tailwind CSS
- 📱 Fully responsive design
- 🔐 Role-based authentication
- 📊 Interactive dashboards
- 👥 Student management
- 📚 Teacher management
- 📝 Attendance tracking
- 📈 Grades management
- ⚡ Real-time data updates

## Tech Stack

- **React 18** - UI library
- **React Router v6** - Navigation
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **Lucide React** - Icons

## Getting Started

### Prerequisites

- Node.js 14+ and npm

### Installation

```bash
cd frontend
npm install
```

### Configuration

Create a `.env` file in the frontend root:

```env
REACT_APP_API_URL=http://localhost:8000/api/v1
REACT_APP_BACKEND_URL=http://localhost:8000
```

### Running Development Server

```bash
npm start
```

The app will open at `http://localhost:3000`

### Building for Production

```bash
npm build
```

## Project Structure

```
src/
├── components/          # Reusable components
│   ├── Navbar.js
│   └── Sidebar.js
├── pages/              # Page components
│   ├── LandingPage.js
│   ├── LoginPage.js
│   ├── Dashboard.js
│   ├── Students.js
│   ├── Teachers.js
│   ├── Attendance.js
│   └── Grades.js
├── services/           # API services
│   └── api.js
├── App.js              # Main app component
├── index.js            # Entry point
└── index.css           # Global styles
```

## Key Features

### Authentication
- User login with JWT tokens
- Token refresh mechanism
- Protected routes

### Dashboard
- Role-specific dashboards
- Real-time statistics
- Performance metrics

### Student Management
- View all students
- Search and filter
- Add/edit/delete students
- Enrollment tracking

### Teacher Management
- Manage teacher profiles
- View specializations
- Assign subjects
- Experience tracking

### Attendance
- Mark daily attendance
- Bulk marking
- Attendance history
- Reports and analytics

### Grades
- Record student grades
- Auto-grade assignment (A-F)
- Class rankings
- Performance analytics

## Styling

Uses Tailwind CSS with custom configuration:
- Primary color: `#0066cc` (Blue)
- Secondary color: `#00a8e8` (Cyan)
- Accent color: `#00d4ff`
- Success: `#10b981` (Green)
- Danger: `#ef4444` (Red)

## API Integration

All API calls go through the `services/api.js` file which handles:
- Base URL configuration
- Authentication token injection
- Error handling
- Request/response interceptors

## Demo Credentials

```
Email: admin@example.com
Password: admin123
```

## Deployment

### Using Docker

```bash
docker build -t beach-academy-frontend .
docker run -p 3000:3000 beach-academy-frontend
```

### Traditional Deployment

1. Build the app: `npm build`
2. Serve the `build` folder with a web server
3. Configure your server to route all requests to `index.html` (SPA)

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Troubleshooting

### API Connection Issues
- Ensure backend is running on `http://localhost:8000`
- Check CORS configuration in Django settings
- Verify API endpoints in `services/api.js`

### Login Issues
- Check user credentials
- Verify JWT tokens are being saved in localStorage
- Check browser console for errors

### Styling Issues
- Clear browser cache
- Rebuild CSS: `npm run build`

## Contributing

1. Create a feature branch
2. Make your changes
3. Submit a pull request

## License

MIT License - see LICENSE file for details
