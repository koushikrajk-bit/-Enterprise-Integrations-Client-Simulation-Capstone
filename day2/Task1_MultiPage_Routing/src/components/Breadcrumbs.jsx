import { Link, useLocation } from "react-router-dom";

function Breadcrumbs() {
  const location = useLocation();
  const segments = location.pathname.split("/").filter(Boolean);

  const crumbs = [
    { label: "Home", path: "/" }
  ];

  let currentPath = "";

  segments.forEach((segment) => {
    currentPath += `/${segment}`;

    let label = segment
      .replaceAll("-", " ")
      .replace(/\b\w/g, (letter) => letter.toUpperCase());

    if (/^\d+$/.test(segment)) {
      label = `Product ${segment}`;
    }

    crumbs.push({
      label,
      path: currentPath
    });
  });

  return (
    <div className="breadcrumbs">
      {crumbs.map((crumb, index) => (
        <span key={crumb.path}>
          {index > 0 && " / "}
          {index === crumbs.length - 1 ? (
            <strong>{crumb.label}</strong>
          ) : (
            <Link to={crumb.path}>{crumb.label}</Link>
          )}
        </span>
      ))}
    </div>
  );
}

export default Breadcrumbs;
