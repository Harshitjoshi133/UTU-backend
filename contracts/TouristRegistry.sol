// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

/**
 * @title TouristRegistry
 * @dev Smart contract for registering and verifying tourist identities on Polygon
 * @author UTU Team
 */
contract TouristRegistry {
    
    struct Tourist {
        string data;           // JSON string containing tourist information
        uint256 timestamp;     // Registration timestamp
        bool isActive;         // Active status
        address registeredBy;  // Address that registered this tourist
    }
    
    // Mapping from tourist hash to tourist data
    mapping(bytes32 => Tourist) private tourists;
    
    // Mapping to track registered tourist hashes
    mapping(bytes32 => bool) public registeredTourists;
    
    // Events
    event TouristRegistered(
        bytes32 indexed touristHash,
        address indexed registeredBy,
        uint256 timestamp
    );
    
    event TouristStatusUpdated(
        bytes32 indexed touristHash,
        bool isActive,
        uint256 timestamp
    );
    
    // Modifiers
    modifier onlyRegistered(bytes32 _touristHash) {
        require(registeredTourists[_touristHash], "Tourist not registered");
        _;
    }
    
    /**
     * @dev Register a new tourist on the blockchain
     * @param _touristHash Unique hash identifier for the tourist
     * @param _touristData JSON string containing tourist information
     * @return success Boolean indicating successful registration
     */
    function registerTourist(
        bytes32 _touristHash,
        string memory _touristData
    ) public returns (bool success) {
        require(!registeredTourists[_touristHash], "Tourist already registered");
        require(bytes(_touristData).length > 0, "Tourist data cannot be empty");
        
        tourists[_touristHash] = Tourist({
            data: _touristData,
            timestamp: block.timestamp,
            isActive: true,
            registeredBy: msg.sender
        });
        
        registeredTourists[_touristHash] = true;
        
        emit TouristRegistered(_touristHash, msg.sender, block.timestamp);
        
        return true;
    }
    
    /**
     * @dev Get tourist information by hash
     * @param _touristHash Hash identifier of the tourist
     * @return data Tourist data as JSON string
     * @return timestamp Registration timestamp
     * @return isActive Current active status
     */
    function getTourist(bytes32 _touristHash) 
        public 
        view 
        onlyRegistered(_touristHash)
        returns (
            string memory data,
            uint256 timestamp,
            bool isActive
        ) 
    {
        Tourist memory tourist = tourists[_touristHash];
        return (tourist.data, tourist.timestamp, tourist.isActive);
    }
    
    /**
     * @dev Verify if a tourist is registered and active
     * @param _touristHash Hash identifier of the tourist
     * @return verified Boolean indicating if tourist is verified and active
     */
    function verifyTourist(bytes32 _touristHash) 
        public 
        view 
        returns (bool verified) 
    {
        return registeredTourists[_touristHash] && tourists[_touristHash].isActive;
    }
    
    /**
     * @dev Update tourist active status (only by original registrar)
     * @param _touristHash Hash identifier of the tourist
     * @param _isActive New active status
     */
    function updateTouristStatus(bytes32 _touristHash, bool _isActive) 
        public 
        onlyRegistered(_touristHash)
    {
        require(
            tourists[_touristHash].registeredBy == msg.sender,
            "Only original registrar can update status"
        );
        
        tourists[_touristHash].isActive = _isActive;
        
        emit TouristStatusUpdated(_touristHash, _isActive, block.timestamp);
    }
    
    /**
     * @dev Get the address that registered a tourist
     * @param _touristHash Hash identifier of the tourist
     * @return registrar Address of the registrar
     */
    function getTouristRegistrar(bytes32 _touristHash) 
        public 
        view 
        onlyRegistered(_touristHash)
        returns (address registrar) 
    {
        return tourists[_touristHash].registeredBy;
    }
    
    /**
     * @dev Check if a tourist hash is registered
     * @param _touristHash Hash identifier to check
     * @return registered Boolean indicating registration status
     */
    function isTouristRegistered(bytes32 _touristHash) 
        public 
        view 
        returns (bool registered) 
    {
        return registeredTourists[_touristHash];
    }
}