% 1. Initialize the Kalman Filter
% Assume we detected an object at coordinate [100, 150]
initialLocation = [100, 150]; 

kalmanFilter = configureKalmanFilter('ConstantVelocity', ...
    initialLocation, ...          % Initial [x, y] position
    [20, 20], ...                 % Initial estimate error (variance)
    [5, 5], ...                   % Motion noise
    10);                          % Measurement noise

% 2. Tracking Loop (Simulated for 20 frames)
for frame = 1:20
    % Step A: Predict the next location 
    % (Crucial for handling occlusions when measurements are missing!)
    predictedLocation = predict(kalmanFilter);

    % Simulate getting a noisy object detection from a camera sensor
    % (In reality, you would use detectObjects, blobAnalysis, or YOLO here)
    detectedLocation = initialLocation + [frame*5, frame*2] + randn(1,2)*2; 

    % Step B: Correct the filter state with the new sensor measurement
    trackedLocation = correct(kalmanFilter, detectedLocation);

    % Display results
    fprintf('Frame %d | Predicted: [%.1f, %.1f] | Tracked: [%.1f, %.1f]\n', ...
        frame, predictedLocation(1), predictedLocation(2), trackedLocation(1), trackedLocation(2));
end
