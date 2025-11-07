import React from 'react'

const StateCard = ({ state }) => {
  const formatPopulation = (population) => {
    return population?.toLocaleString() || 'N/A'
  }

  const getLandmarksArray = (landmarks) => {
    if (!landmarks) return ['No landmarks listed']
    return landmarks.split(',').map(landmark => landmark.trim())
  }

  return (
    <div className="state-card">
      <div className="state-header">
        <h3 className="state-name">{state.name}</h3>
        <p className="state-capital">Capital: {state.capital}</p>
      </div>
      
      <div className="state-body">
        <div className="state-info">
          <span className="info-label">Region:</span>
          {state.region}
        </div>
        
        <div className="state-info">
          <span className="info-label">Slogan:</span>
          "{state.slogan || 'No slogan available'}"
        </div>
        
        <div className="state-info">
          <span className="info-label">Population:</span>
          {formatPopulation(state.population)}
        </div>
        
        <div className="landmarks">
          <div className="landmarks-title">Notable Landmarks:</div>
          <ul className="landmark-list">
            {getLandmarksArray(state.landmarks).map((landmark, index) => (
              <li key={index} className="landmark-item">
                {landmark}
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  )
}

export default StateCard;