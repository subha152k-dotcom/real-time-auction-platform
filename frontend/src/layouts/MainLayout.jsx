import Navbar from "../components/Navbar";

function MainLayout({ children }) {
  return (
    <>
      <Navbar />
      <div className="container-fluid mt-3">
        {children}
      </div>
    </>
  );
}

export default MainLayout;