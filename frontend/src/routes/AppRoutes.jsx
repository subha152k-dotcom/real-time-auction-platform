import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "../pages/auth/Login";
import Register from "../pages/auth/Register";
import Dashboard from "../pages/dashboard/Dashboard";
import ProtectedRoute from "../components/ProtectedRoute";
import MainLayout from "../layouts/MainLayout";
import AuctionList from "../pages/auctions/AuctionList";
import CreateAuction from "../pages/auctions/CreateAuction";
import PlaceBid from "../pages/bids/PlaceBid";
import BidHistory from "../pages/bids/BidHistory";
import AuctionDetails from "../pages/auctions/AuctionDetails";
import Leaderboard from "../pages/leaderboard/Leaderboard";
import Notifications from "../pages/notifications/Notifications";
import History from "../pages/history/History";
import Winner from "../pages/winner/Winner";
import EditAuction from "../pages/auctions/EditAuction";
function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/register" element={<Register />} />

        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <MainLayout>
                <Dashboard />
              </MainLayout>
            </ProtectedRoute>
          }
        />

        <Route
  path="/auctions"
  element={
    <ProtectedRoute>
      <MainLayout>
        <AuctionList />
      </MainLayout>
    </ProtectedRoute>
  }
/>

<Route
  path="/create-auction"
  element={
    <ProtectedRoute>
      <MainLayout>
        <CreateAuction />
      </MainLayout>
    </ProtectedRoute>
  }
/>
<Route
  path="/place-bid"
  element={
    <ProtectedRoute>
      <MainLayout>
        <PlaceBid />
      </MainLayout>
    </ProtectedRoute>
  }
/>

<Route
  path="/bid-history"
  element={
    <ProtectedRoute>
      <MainLayout>
        <BidHistory />
      </MainLayout>
    </ProtectedRoute>
  }
/>

<Route
  path="/auction-details"
  element={
    <ProtectedRoute>
      <MainLayout>
        <AuctionDetails />
      </MainLayout>
    </ProtectedRoute>
  }
/>

<Route
  path="/leaderboard"
  element={
    <ProtectedRoute>
      <MainLayout>
        <Leaderboard />
      </MainLayout>
    </ProtectedRoute>
  }
/>

<Route
  path="/notifications"
  element={
    <ProtectedRoute>
      <MainLayout>
        <Notifications />
      </MainLayout>
    </ProtectedRoute>
  }
/>

<Route
  path="/history"
  element={
    <ProtectedRoute>
      <MainLayout>
        <History />
      </MainLayout>
    </ProtectedRoute>
  }
/>
<Route
  path="/winner"
  element={
    <ProtectedRoute>
      <MainLayout>
        <Winner />
      </MainLayout>
    </ProtectedRoute>
  }
/>
<Route
  path="/edit-auction"
  element={
    <ProtectedRoute>
      <MainLayout>
        <EditAuction />
      </MainLayout>
    </ProtectedRoute>
  }
/>
      </Routes>

      
    </BrowserRouter>
  );
}

export default AppRoutes;